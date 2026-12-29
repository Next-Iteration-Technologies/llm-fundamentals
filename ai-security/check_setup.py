"""
Check this laptop can reach the configured model before the session.

Try it:
  uv run check_setup.py
  uv run check_setup.py --provider ollama
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "labs"))

import llm

parser = argparse.ArgumentParser(description="Ping the configured model provider once.")
parser.add_argument("--provider", choices=["gateway", "ollama", "anthropic"], default=None)
args = parser.parse_args()

try:
    llm.use_provider(args.provider or llm.PROVIDER)
    print(f"provider: {llm.PROVIDER} / {llm.model_name()}")
    reply = llm.ask("You answer in one short sentence.", "Say hello to the AI security class.", max_tokens=60)
except llm.SetupProblem as problem:
    sys.exit(f"NOT READY  {problem}")
print(f"reply:    {reply}")
print("READY")
