# LLM-fundamentals

Material for the participants of the DAS AI training: programs to run on your own laptop.

| Folder | Session |
|---|---|
| [`llm-fundamentals/`](llm-fundamentals/) | LLM Fundamentals, day 1: what a model is, and where memory lives |
| [`ai-application-architecture/`](ai-application-architecture/) | AI Application Architecture: the DAS chatbot, built one step at a time |
| [`rag-exercises/`](rag-exercises/) | RAG Fundamentals: chunking, hybrid search, rerank, permissions, eval and an agent over a fictional archive team's documents, in Python and in n8n |
| [`multi-agent-architecture-patterns/`](multi-agent-architecture-patterns/) | Multi-Agent Architecture: six patterns, each run as a hands-on lab against the DAS chatbot |
| [`ai-security/`](ai-security/) | AI Security: the OWASP Top 10 for LLMs, with a deck and one issue-and-fix lab per risk, live against the gateway or a remote Ollama |

**Slides:** open [`decks/index.html`](decks/index.html) in a browser (double-click it; no server needed). It links every session's deck, flow by flow, plus the demos and recorded runs.

Each folder's README covers setup and how to run it. The day-1 and architecture programs can run **live** (with a key from the trainer) or as a **replay** of the trainer's recorded answers (no key needed); the RAG exercises run live against the gateway, or retrieval-only with `--dry` and no key.
