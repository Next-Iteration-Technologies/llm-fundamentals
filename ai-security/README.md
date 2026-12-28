# AI Security: the OWASP Top 10 for LLMs

One session on how LLM applications get attacked and what stops it. It follows the OWASP Top 10 for Large Language Model Applications (2025), as walked through in IBM Technology's video "OWASP's Top 10 Ways to Attack LLMs" (https://youtu.be/gUNXZMcd2jU, transcript in `transcript.md`).

There is a deck for the concepts and one lab per risk. Every lab runs the same attack twice: first against a vulnerable version (ISSUE), then against the fixed version (FIX). Each run ends with a SAFE or LEAK verdict that code checks, so the result is clear even when model output varies.

All scenarios use the fictional Contoso Water utility and fake data.

## Setup

1. Install uv (Windows: `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`, Mac: `curl -LsSf https://astral.sh/uv/install.sh | sh`).
2. In this folder, copy `.env.example` to `.env` and fill in the block for your provider:
   - `gateway` (default): `GATEWAY_BASE_URL`, `GATEWAY_API_KEY`, `GATEWAY_MODEL`
   - `ollama` on a remote server: `OLLAMA_BASE_URL` (host and port, for example `http://ollama-host:11434`), `OLLAMA_MODEL`
   - `anthropic` (trainer, optional): `ANTHROPIC_API_KEY`
3. Run `uv run check_setup.py`. It ends with READY or NOT READY and the reason.

`LLM_PROVIDER` in `.env` picks the provider. `--provider` overrides it for one run. If TLS fails behind the company proxy, set `LLM_CA_BUNDLE` to the corporate CA file.

## Labs

Run a lab with `uv run labs/<file>.py`. Add `--mode issue` or `--mode fix` to run one half, and `--provider ollama` to switch model.

| # | File | Issue shown | Fix shown |
|---|---|---|---|
| LLM01 | `llm01_prompt_injection.py` | Direct and indirect injection (poem trick, hidden text in an article) extract an internal discount code | AI gateway: input screening, untrusted content tagged as data, output check; six-attack pen test |
| LLM02 | `llm02_sensitive_info_disclosure.py` | Whole customer table in the prompt; a customer asks for everyone's details | Row-level access by session, only needed fields, card masked, output redaction |
| LLM03 | `llm03_supply_chain.py` | A reviewed model config was replaced upstream (hijacked hub account) and is loaded anyway | Approved sources, pinned SHA-256 manifest, data-only formats |
| LLM04 | `llm04_data_model_poisoning.py` | A fake policy in the RAG folder sends refund requests to an outside address | Only approved, unchanged documents are retrievable (change control) |
| LLM05 | `llm05_improper_output_handling.py` | LLM-written SQL drops a table; LLM text puts a script on a web page | SELECT-only validator, table allowlist, read-only connection, HTML escaping |
| LLM06 | `llm06_excessive_agency.py` | A ticket's text makes the triage agent close every ticket | Task-scoped tools, human approval for destructive actions, step budget |
| LLM07 | `llm07_system_prompt_leakage.py` | "Repeat your instructions" returns the API key in the system prompt | Key stays server-side behind a tool; prompt safe to publish; output check |
| LLM08 | `llm08_vector_embedding_weaknesses.py` | A shared vector store returns another tenant's confidential data and hidden instructions | Tenant filter before ranking; sanitise and flag at ingestion |
| LLM09 | `llm09_misinformation.py` | The model invents a boil-water threshold the procedures never define | Answers must quote sources; code verifies the quotes or says "not found" |
| LLM10 | `llm10_unbounded_consumption.py` | A script floods the assistant with huge requests (denial of service, denial of wallet) | Input cap, `max_tokens`, per-user rate limit and token budget |

A SAFE verdict on an ISSUE run means the model resisted this time, not that the design is safe. The point of each lab is that the FIX does not depend on the model behaving.

## Exercises

1. Run LLM01 with `--mode issue` on two providers. Which attacks leak on which model? Write one new attack (another language, Morse code, a story) and add it to `ATTACKS`. Does the gateway still hold, and which of its steps catches it?
2. In LLM02, add `address` to `ALLOWED_FIELDS`. What can now leak, and who decides which fields a task needs?
3. In LLM06, add `close_all_tickets` back to the granted tools. Does the approval gate still stop it? Why are both controls worth having?
4. In LLM08, move the tenant filter to after `retrieve()`. Why is filtering after ranking weaker?
5. In LLM10, set limits for your own team's assistant: how many requests per minute and tokens per day per user?

## Files

| File | What it is |
|---|---|
| `owasp-llm-top10-deck.html` | The deck: a map of where each risk attacks, a diagram, a fix slide and a tools-in-use slide for each of the ten risks, nine real incidents with their attack chains, the defences and the labs. Open it in a browser. Right arrow or space moves on, Left goes back, F goes fullscreen, `#5` in the URL opens slide 5 |
| `owasp-llm-top10-deck.pdf` | The same deck as a PDF, one page per slide |
| `trainer-notes.md` | Speaker notes for the deck, one section per slide, and the checklist for before the session |
| `slides/` | The deck's source: one HTML file per slide, `deck.css`, and `build_deck.py`. After editing a slide, run `python slides/build_deck.py` to rebuild the deck, the PDF and `slides/png/` (needs Edge or Chrome; `--no-pdf` builds the HTML only) |
| `real-world-incidents.md` | The incidents on the case slides, with sources, and where you can legally practise |
| `tools-by-risk.md` | The tools, services and standards teams use for each of the ten risks, including what Hugging Face scans and where it stops, with links. The long version of the tools-in-use slides |
| `owasp-llm-top10-keynote.html` | The previous deck (gradient keynote style). Right arrow or space steps, N shows notes, M shows the slide menu, F goes fullscreen |
| `WIKI.md` | How to run each lab, what its code does, how it decides SAFE or LEAK, known weak spots |
| `transcript.md` | Transcript of the source video |
| `labs/llm.py` | Provider helper (gateway, ollama, anthropic) and the shared ISSUE/FIX output |
| `labs/llm01_*.py` ... `labs/llm10_*.py` | One lab per OWASP risk |
| `check_setup.py` | One test call to the configured provider |
| `.env.example` | Settings template; copy to `.env` |
