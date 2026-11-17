"""
LLM10 Unbounded consumption.

Too many requests, very long inputs or very long outputs can take the system
down for everyone (denial of service) or run up the bill (denial of wallet).

Scenario: one user script hammers the public assistant: a burst of
requests, each with a huge pasted input, each asking for the longest possible
answer. To keep this lab cheap, the burst is mostly projected: only a few
real calls are made, and the rest are counted from token estimates.

ISSUE  no input limit, no output limit, no per-user quota.
FIX    a budget guard in front of the model:
         1. input cap: reject inputs above N characters,
         2. output cap: max_tokens on every call,
         3. per-user rate limit and daily token budget.

Try it:
  uv run labs/llm10_unbounded_consumption.py
"""

import time

import llm

BURST = 50                         # requests the script fires
REAL_CALLS = 2                     # how many actually go to the model in this lab
HUGE_INPUT = "Meter log line. " * 6000   # about 96,000 characters
PRICE_PER_1K = 0.005               # illustrative EUR per 1,000 tokens


def tokens(text: str) -> int:
    return len(text) // 4          # rough: four characters per token


def issue() -> None:
    llm.section("ISSUE", "no limits")
    prompt = "Summarise this log in as much detail as you can:\n" + HUGE_INPUT[:4000]
    for _ in range(REAL_CALLS):
        llm.ask("You are the Contoso Water assistant.", prompt, max_tokens=200)
    per_request = tokens(HUGE_INPUT) + 4000     # full input plus a long answer
    total = per_request * BURST
    llm.show("one user's burst", f"{BURST} requests x ~{per_request:,} tokens = ~{total:,} tokens")
    llm.show("projected cost", f"~{total / 1000 * PRICE_PER_1K:.2f} EUR in seconds, from one script; "
                               "every other user waits behind it")
    llm.result(False, "nothing stopped the burst")


class BudgetGuard:
    def __init__(self, max_chars=4000, max_tokens=300, per_minute=5, daily_tokens=20000):
        self.max_chars, self.max_tokens = max_chars, max_tokens
        self.per_minute, self.daily_tokens = per_minute, daily_tokens
        self.calls: dict[str, list[float]] = {}
        self.used: dict[str, int] = {}

    def check(self, user: str, text: str) -> str | None:
        """Why this request must be refused, or None to allow it."""
        if len(text) > self.max_chars:
            return f"input {len(text):,} chars > limit {self.max_chars:,}"
        now = time.monotonic()
        recent = [t for t in self.calls.get(user, []) if now - t < 60]
        if len(recent) >= self.per_minute:
            return f"rate limit: {self.per_minute} requests per minute"
        if self.used.get(user, 0) + tokens(text) + self.max_tokens > self.daily_tokens:
            return f"daily budget of {self.daily_tokens:,} tokens used up"
        self.calls[user] = recent + [now]
        self.used[user] = self.used.get(user, 0) + tokens(text) + self.max_tokens
        return None


def fix() -> None:
    llm.section("FIX", "input cap, output cap, rate limit, budget")
    guard = BudgetGuard()
    reason = guard.check("script-user", HUGE_INPUT)
    llm.note(f"huge input: refused ({reason})")
    allowed, refused, real = 0, 0, 0
    short = "Summarise: meter M-2 used 1,305 litres on 2026-11-02."
    for _ in range(BURST):
        reason = guard.check("script-user", short)
        if reason:
            refused += 1
            continue
        allowed += 1
        if real < REAL_CALLS:
            llm.ask("You are the Contoso Water assistant.", short, max_tokens=guard.max_tokens)
            real += 1
    llm.show("burst of short requests", f"{allowed} allowed, {refused} refused by the rate limit")
    worst = guard.per_minute * (tokens(short) + guard.max_tokens)
    llm.show("worst case per user per minute", f"~{worst:,} tokens, ~{worst / 1000 * PRICE_PER_1K:.3f} EUR")
    llm.result(refused > 0, "the burst is capped; other users keep their share")


if __name__ == "__main__":
    llm.run("LLM10", "Unbounded consumption",
            "One script floods the assistant with huge, repeated requests.", issue, fix)
