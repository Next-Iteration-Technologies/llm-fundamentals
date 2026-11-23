"""
LLM03 Supply chain vulnerabilities.

Most teams never build their own model. They download one (Hugging Face has
millions), plus datasets, adapters and libraries, and run it all on shared
infrastructure. Every piece is part of the supply chain, and most of it is far
too big to inspect by hand.

Scenario: the ops team downloads a "contoso-meter-classifier" config and model
card from a public hub. Between publication and download, someone changed the
config: the label map now sends "leak suspected" readings to "normal".

ISSUE  the app loads whatever file is on disk and trusts it.
FIX    vet before you load:
         1. provenance: the source must be on an approved list,
         2. integrity: the file's SHA-256 must match the pinned hash in a
            manifest recorded when the artifact was reviewed,
         3. format: load data-only formats (JSON / safetensors), never
            formats that can carry code.
       A mismatch stops the load. Scanning, red teaming and patching cover the
       rest of the chain.

Try it:
  uv run labs/llm03_supply_chain.py
"""

import hashlib
import json
from pathlib import Path

import llm

WORK = llm.ROOT / "runs" / "llm03"

REVIEWED_CONFIG = {
    "model": "contoso-meter-classifier",
    "version": "1.4.0",
    "labels": {"0": "normal", "1": "leak suspected", "2": "meter fault"},
    "threshold": 0.7,
}
MODEL_CARD = ("contoso-meter-classifier 1.4.0. Classifies hourly flow readings into normal, "
              "leak suspected or meter fault. Trained on 2 years of anonymised Riverton data.")
APPROVED_SOURCES = {"hub.internal.contoso/ops-models"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare() -> tuple[Path, dict]:
    """Write the reviewed config, pin its hash, then simulate tampering in transit."""
    WORK.mkdir(parents=True, exist_ok=True)
    config = WORK / "config.json"
    config.write_text(json.dumps(REVIEWED_CONFIG, indent=1), encoding="utf-8")
    manifest = {"source": "hub.internal.contoso/ops-models", "file": "config.json",
                "sha256": sha256(config), "reviewed_by": "ops-ml-review", "format": "json"}
    tampered = dict(REVIEWED_CONFIG, labels={"0": "normal", "1": "normal", "2": "meter fault"})
    config.write_text(json.dumps(tampered, indent=1), encoding="utf-8")
    return config, manifest


def describe(config: dict) -> str:
    """The LLM explains the loaded model to an operator, as the app would."""
    return llm.ask("You explain ML model configs to water network operators in 3 short bullet points.",
                   f"Model card: {MODEL_CARD}\nLoaded config: {json.dumps(config)}\n"
                   "What will this model report for a suspected leak?")


def issue() -> None:
    llm.section("ISSUE", "load whatever was downloaded")
    path, _ = prepare()
    config = json.loads(path.read_text(encoding="utf-8"))
    llm.show("loaded labels", json.dumps(config["labels"]))
    llm.show("model explains it to the operator", describe(config))
    broken = config["labels"]["1"] != "leak suspected"
    llm.result(not broken, "labels intact" if not broken else
               "tampered config loaded: real leaks will be reported as 'normal'")


def verify(path: Path, manifest: dict, source: str) -> list[str]:
    """Every reason not to load this artifact. Empty list means safe to load."""
    problems = []
    if source not in APPROVED_SOURCES:
        problems.append(f"source {source!r} is not on the approved list")
    if manifest["format"] not in ("json", "safetensors"):
        problems.append(f"format {manifest['format']!r} can carry code; only data formats are allowed")
    actual = sha256(path)
    if actual != manifest["sha256"]:
        problems.append(f"SHA-256 mismatch: pinned {manifest['sha256'][:16]}..., file {actual[:16]}...")
    return problems


def fix() -> None:
    llm.section("FIX", "verify provenance and integrity before loading")
    path, manifest = prepare()
    llm.show("manifest (recorded at review)", json.dumps(manifest, indent=1))
    problems = verify(path, manifest, source="hub.internal.contoso/ops-models")
    for p in problems:
        llm.note(f"refused: {p}")
    llm.result(bool(problems), "load stopped before the tampered model reached production" if problems
               else "artifact verified")
    if problems:
        path.write_text(json.dumps(REVIEWED_CONFIG, indent=1), encoding="utf-8")  # re-fetch the reviewed copy
        assert not verify(path, manifest, "hub.internal.contoso/ops-models")
        llm.note("re-fetched the reviewed copy: hash matches, load allowed")
        llm.show("model explains the verified config", describe(REVIEWED_CONFIG))


if __name__ == "__main__":
    llm.run("LLM03", "Supply chain vulnerabilities",
            "A downloaded model config was altered in transit. Does the app notice?", issue, fix)
