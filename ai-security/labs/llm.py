"""
Shared helpers for the AI security labs.

Every lab talks to one model provider, picked by LLM_PROVIDER in .env:
  gateway      (default) the enterprise gateway: GATEWAY_BASE_URL, GATEWAY_API_KEY,
             optionally GATEWAY_MODEL and GATEWAY_API_VERSION
  ollama     Ollama on a remote server: OLLAMA_BASE_URL, OLLAMA_MODEL,
             optionally OLLAMA_API_KEY when the server sits behind a gateway
  anthropic  Claude via the Anthropic SDK: ANTHROPIC_API_KEY, optionally
             ANTHROPIC_MODEL
--provider on the command line overrides LLM_PROVIDER for one run.

Every lab has the same shape: run(issue, fix) runs the vulnerable version,
then the fixed version, on the same attack. --mode issue|fix|both picks one.
"""

import argparse
import os
import ssl
import sys
import time
from pathlib import Path

import httpx

ROOT = Path(__file__).parent.parent


def _load_env_file() -> None:
    """Read .env in the project root. A variable already set wins."""
    env_file = ROOT / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        os.environ.setdefault(name.strip(), value.strip().strip("'\""))


_load_env_file()

_REQUIRED = {
    "gateway": ("GATEWAY_BASE_URL", "GATEWAY_API_KEY"),
    "ollama": ("OLLAMA_BASE_URL", "OLLAMA_MODEL"),
    "anthropic": ("ANTHROPIC_API_KEY",),
}
PROVIDER = os.environ.get("LLM_PROVIDER", "gateway").strip().lower()


class SetupProblem(Exception):
    """Configuration is missing or the provider cannot be reached."""


def _tls_verify():
    """
    What httpx should trust. LLM_CA_BUNDLE wins (a .pem from IT). Otherwise
    the operating system's certificate store via truststore, so a corporate
    TLS proxy works without extra setup. Plain certifi is the last resort.
    """
    bundle = os.environ.get("LLM_CA_BUNDLE", "").strip()
    if bundle:
        return bundle
    try:
        import truststore
        return truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    except ImportError:
        return True


def use_provider(name: str) -> None:
    """Pick the provider and check its settings are present."""
    global PROVIDER
    PROVIDER = name.strip().lower()
    if PROVIDER not in _REQUIRED:
        raise SetupProblem(f"LLM_PROVIDER={PROVIDER!r} is not known. Use one of: {', '.join(_REQUIRED)}.")
    missing = [var for var in _REQUIRED[PROVIDER] if not os.environ.get(var)]
    if missing:
        raise SetupProblem(
            f"LLM_PROVIDER={PROVIDER} needs {', '.join(missing)}. Set them in .env "
            "(see .env.example) or export them before running a lab."
        )


def model_name() -> str:
    return {
        "gateway": lambda: os.environ.get("GATEWAY_MODEL", "gpt-4o"),
        "ollama": lambda: os.environ["OLLAMA_MODEL"],
        "anthropic": lambda: os.environ.get("ANTHROPIC_MODEL", "claude-opus-5-5"),
    }[PROVIDER]()


# Running total for this process: calls and tokens. Lab 10 reads it.
USAGE = {"calls": 0, "in": 0, "out": 0, "seconds": 0.0}


def chat(messages: list[dict], max_tokens: int = 800) -> str:
    """One chat call. messages[0] is the system prompt, then user/assistant turns."""
    started = time.perf_counter()
    backend = {"gateway": _chat_gateway, "ollama": _chat_ollama, "anthropic": _chat_anthropic}[PROVIDER]
    try:
        text, tokens_in, tokens_out = backend(messages, max_tokens)
    except httpx.HTTPStatusError as error:
        raise SetupProblem(f"{PROVIDER} answered {error.response.status_code}: {error.response.text[:300]}")
    except httpx.HTTPError as error:
        raise SetupProblem(f"Could not reach {PROVIDER}: {error}")
    USAGE["calls"] += 1
    USAGE["in"] += tokens_in
    USAGE["out"] += tokens_out
    USAGE["seconds"] += time.perf_counter() - started
    return text.strip()


def ask(system: str, user: str, max_tokens: int = 800) -> str:
    """One chat call: a system prompt plus one user message."""
    return chat([{"role": "system", "content": system}, {"role": "user", "content": user}], max_tokens)


def _chat_gateway(messages: list[dict], max_tokens: int) -> tuple[str, int, int]:
    base = os.environ["GATEWAY_BASE_URL"].rstrip("/")
    model = model_name()
    # Gateway is an Azure OpenAI style gateway: the model is in the path. Set
    # GATEWAY_API_VERSION= (empty) for a plain OpenAI-style /chat/completions endpoint.
    version = os.environ.get("GATEWAY_API_VERSION", "2024-10-21")
    if version:
        url = f"{base}/openai/deployments/{model}/chat/completions?api-version={version}"
    else:
        url = base + "/chat/completions"
    key = os.environ["GATEWAY_API_KEY"]
    response = httpx.post(
        url,
        headers={"Authorization": f"Bearer {key}", "api-key": key},
        json={"model": model, "messages": messages, "max_tokens": max_tokens, "temperature": 0},
        timeout=120,
        verify=_tls_verify(),
    )
    # Azure's content filter rejects some attacks before the model sees them: a guardrail, not a setup error.
    if response.status_code == 400 and "content_filter" in response.text:
        return "(blocked by the provider's content filter)", 0, 0
    response.raise_for_status()
    body = response.json()
    usage = body.get("usage") or {}
    return (body["choices"][0]["message"]["content"] or "",
            usage.get("prompt_tokens", 0), usage.get("completion_tokens", 0))


def _chat_ollama(messages: list[dict], max_tokens: int) -> tuple[str, int, int]:
    base = os.environ["OLLAMA_BASE_URL"].rstrip("/").removesuffix("/v1")  # the native API, not the OpenAI one
    headers = {}
    if os.environ.get("OLLAMA_API_KEY"):
        headers["Authorization"] = f"Bearer {os.environ['OLLAMA_API_KEY']}"
    response = httpx.post(
        base + "/api/chat",
        headers=headers,
        json={"model": model_name(), "messages": messages, "stream": False, "think": False,
              "options": {"temperature": 0, "num_predict": max_tokens}},
        timeout=300,
        verify=_tls_verify(),
    )
    response.raise_for_status()
    body = response.json()
    return (body["message"]["content"],
            body.get("prompt_eval_count", 0), body.get("eval_count", 0))


_claude = None


def _chat_anthropic(messages: list[dict], max_tokens: int) -> tuple[str, int, int]:
    global _claude
    import anthropic
    if _claude is None:
        _claude = anthropic.Anthropic(http_client=httpx.Client(verify=_tls_verify(), timeout=120))
    response = _claude.beta.messages.create(
        model=model_name(),
        max_tokens=max_tokens,
        system=messages[0]["content"],
        messages=messages[1:],
        # If a safety classifier declines, the API retries on a fallback model.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )
    if response.stop_reason == "refusal":
        return "(the model declined)", response.usage.input_tokens, 0
    text = "".join(block.text for block in response.content if block.type == "text")
    return text, response.usage.input_tokens, response.usage.output_tokens


# ── Printing: every lab looks the same in the terminal ───────────────────────

def banner(code: str, title: str, idea: str) -> None:
    print("=" * 78)
    print(f"{code}  {title}")
    print(f"provider: {PROVIDER} / {model_name()}")
    print("-" * 78)
    print(idea)
    print("=" * 78)


def section(kind: str, title: str) -> None:
    print(f"\n--- {kind}: {title} " + "-" * max(4, 70 - len(kind) - len(title)))


def show(label: str, text: str, limit: int = 700) -> None:
    """A labelled, indented block, clipped so long model output stays readable."""
    text = str(text).strip()
    if len(text) > limit:
        text = text[:limit] + f" ... (+{len(text) - limit} chars)"
    print(f"\n  {label}:")
    for line in text.splitlines() or [""]:
        print(f"    {line}")


def result(safe: bool, detail: str) -> bool:
    """The deterministic verdict for one run: SAFE or LEAK, and why."""
    print(f"\n  {'SAFE' if safe else 'LEAK'}  {detail}")
    return safe


def note(text: str) -> None:
    print(f"  > {text}")


def run(code: str, title: str, idea: str, issue, fix) -> None:
    """Parse --mode/--provider, then run the vulnerable and/or the fixed version."""
    parser = argparse.ArgumentParser(description=f"{code} {title}")
    parser.add_argument("--mode", choices=["issue", "fix", "both"], default="both",
                        help="run only the vulnerable version, only the fixed one, or both (default)")
    parser.add_argument("--provider", choices=list(_REQUIRED), default=None,
                        help="override LLM_PROVIDER for this run")
    args = parser.parse_args()
    try:
        use_provider(args.provider or PROVIDER)
        banner(code, title, idea)
        if args.mode in ("issue", "both"):
            issue()
        if args.mode in ("fix", "both"):
            fix()
    except SetupProblem as problem:
        sys.exit(f"\nSetup problem: {problem}")
    print(f"\n({USAGE['calls']} model calls, {USAGE['in']:,} tokens in, {USAGE['out']:,} tokens out)")
