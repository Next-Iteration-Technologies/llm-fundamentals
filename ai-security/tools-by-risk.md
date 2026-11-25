# Tools, services and process by OWASP LLM risk

What teams already use for the controls in the deck, grouped by the OWASP Top 10 for LLM Applications (2025). Each risk has a "Tools in use" slide in the deck, right after its own slides, showing the classic control you already run, what AI adds, and what changes because the agent has tools; this file is the long version with links.

Not an endorsement and not complete. For a maintained, vendor-tagged list use the OWASP [AI Security Solutions Landscape](https://genai.owasp.org/ai-security-solutions-landscape/), which maps each product to LLM01 to LLM10 and is updated quarterly. Checked November 2026.

**Ownership changes worth knowing:** Lakera is part of Check Point (closed 22 October 2025, [press release](https://www.checkpoint.com/press-releases/check-point-acquires-lakera-to-deliver-end-to-end-ai-security-for-enterprises/)). Protect AI is part of Palo Alto Networks and its products sit in Prisma AIRS (closed 22 July 2025, [press release](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-completes-acquisition-of-protect-ai)). OpenAI announced it is acquiring Promptfoo on 9 March 2026; Promptfoo says the open-source tool stays open source ([OpenAI](https://openai.com/index/openai-to-acquire-promptfoo/), [Promptfoo](https://www.promptfoo.dev/blog/promptfoo-joining-openai/)). Cisco AI Defense came from Cisco's purchase of Robust Intelligence.

---

## Classic security, applied to AI and to an agent

You are not starting from zero. Almost every AI control has a classic twin you already run; AI adds a layer on top, and an agent that can call tools changes where you point the classic control. Deck slide: "You already run most of this".

| Classic: you already run it | New: built for AI | With an agent, also |
|---|---|---|
| WAF, API gateway | AI gateway that screens meaning (Lakera Guard, Prompt Shields, Bedrock Guardrails, Model Armor, LLM Guard, NeMo Guardrails) | Screen what tools bring back (web pages, emails, tool results), not only the user's prompt |
| Input validation, output encoding, parameterised SQL | Output validators (Guardrails AI, NeMo output rails, LLM Guard) | Validate every tool call's arguments against a schema and allowlist before it runs |
| IAM, least privilege, PAM | Task-scoped tools | The agent is its own identity, acting on behalf of the user and never with more rights; it cannot change its own permissions (Copilot CVE-2025-53773) |
| Change approval, four-eyes | Human in the loop | Approval before destructive tool calls |
| DLP, data classification | PII filters in the prompt path (Presidio, LLM Guard, Bedrock Guardrails, Model Armor) | Watch agent egress: emails, tickets, URLs, API calls it makes |
| Secrets management, secret scanning | No secrets in prompts; gateway check for key-shaped output | Tools read secrets server-side; the model only sees results |
| SCA, SBOM, code signing, SLSA | Model scanning, ML-BOM, OpenSSF Model Signing | MCP servers and plug-ins are dependencies: same SCA, pinning and review |
| Sandboxing, network segmentation, egress firewall | (nothing replaces it) | Run agent code in a sandbox; allowlist outbound URLs |
| Rate limits, quotas, budgets | Token-aware limits and budgets | Cap steps, tool calls and spend per task, not only requests per minute |
| SIEM, audit logs | LLM observability (Langfuse, Datadog LLM Observability) | Log every tool call with the user and prompt behind it; alert on unusual tool use |
| Row-level security, tenant isolation | Permission filter before ranking in the vector store | Retrieval runs with the user's permissions, not a service account that sees every tenant |
| Pen testing, SAST, DAST | AI red teaming (promptfoo, garak, PyRIT) | Re-test on every model, prompt or tool change, not once a year |
| QA, four-eyes review of what you publish | Grounding checks, evaluation (Ragas, Giskard) | A wrong answer becomes a wrong action: no source, no action |

---

## LLM01 Prompt injection

Deck fix: prompt rules, an AI gateway that inspects both directions, untrusted content marked as data, pen testing.

- **Classic you already run:** WAF and API gateway, input validation, IDS and SIEM alerts, parameterised queries, pen testing and DAST (Burp Suite, OWASP ZAP).
- **With an agent:** screen what tools bring back, not only what the user types. A WAF sees valid HTTP; the attack is in the meaning.

| Control | Managed / commercial | Open source |
|---|---|---|
| Input and output screening (AI gateway) | Lakera Guard (Check Point), Azure AI Content Safety Prompt Shields (direct and indirect attacks), AWS Bedrock Guardrails (prompt-attack filter), Google Model Armor | [LLM Guard](https://github.com/protectai/llm-guard), [NVIDIA NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails) |
| Injection classifiers | Palo Alto Prisma AIRS, Cisco AI Defense | Meta [Llama Prompt Guard 2 and LlamaFirewall](https://meta-llama.github.io/PurpleLlama/LlamaFirewall/docs/documentation/scanners/prompt-guard-2) ([Meta blog](https://ai.meta.com/blog/ai-defenders-program-llama-protection-tools/)) |
| Red teaming | Lakera red teaming, Prisma AIRS AI red teaming | [promptfoo](https://www.promptfoo.dev), [NVIDIA garak](https://github.com/NVIDIA/garak), [Microsoft PyRIT](https://github.com/Azure/PyRIT) |
| Practice targets | [Lakera Gandalf](https://gandalf.lakera.ai) and Agent Breaker, [PortSwigger Web LLM attacks](https://portswigger.net/web-security/llm-attacks) | Our labs, `labs/llm01_prompt_injection.py` |
| Reference | [MITRE ATLAS](https://atlas.mitre.org) (LLM prompt injection), OWASP [Agentic Top 10](https://genai.owasp.org/download/52117/) ASI01 Agent Goal Hijack | |

## LLM02 Sensitive information disclosure

Deck fix: sanitise data before it goes in, check what comes out, access control, security posture.

- **Classic you already run:** data classification, DLP (Purview, Macie, Google Sensitive Data Protection), RBAC and row-level security, secret scanning.
- **With an agent:** DLP must watch what the agent sends out: emails, tickets, URLs and API calls are egress too.

| Control | Managed / commercial | Open source |
|---|---|---|
| Find and redact PII | AWS Bedrock Guardrails (PII filters), Google Model Armor with Sensitive Data Protection | [Microsoft Presidio](https://github.com/microsoft/presidio), LLM Guard (Anonymize, Sensitive) |
| Data discovery and DLP | Microsoft Purview, Amazon Macie, Google Sensitive Data Protection | |
| Secrets in data and code | GitHub secret scanning | [TruffleHog](https://github.com/trufflesecurity/trufflehog), [Gitleaks](https://github.com/gitleaks/gitleaks) |
| Output check at the gateway | Lakera Guard, Prisma AIRS, Cisco AI Defense | LLM Guard output scanners |
| Test for leaks | | promptfoo (PII and data-leak plugins), garak |
| Reference | NIST AI 600-1 (data privacy), GDPR, EU AI Act | |

## LLM03 Supply chain

Deck fix: vet data, models and suppliers; provenance; pinned hashes; scanning; data formats, never code; vet once, verify everywhere.

- **Classic you already run:** antivirus (ClamAV, VirusTotal), SCA (Dependabot, Snyk, JFrog Xray), SBOM (CycloneDX, SPDX), code signing and SLSA, lockfiles, hash pinning, an internal mirror such as Artifactory. Each has an AI twin below.
- **With an agent:** plug-ins and MCP servers are dependencies the agent runs. Same SCA, pinning and review as libraries.

### What Hugging Face scans

| Scanner | What it does | Source |
|---|---|---|
| Malware scan (ClamAV) | Every file **under 2 GB**, on every commit. Since October 2025 run on Cisco Foundation AI's infrastructure; its updated ClamAV also detects deserialization risks in `.pt` and `.pkl` | [HF docs](https://huggingface.co/docs/hub/security-malware), [Cisco](https://blogs.cisco.com/security/ciscos-foundation-ai-advances-ai-supply-chain-security-with-hugging-face) |
| Pickle import scan | Lists the imports in each pickle without running it (`pickletools.genops`), highlights suspicious ones | [HF docs](https://huggingface.co/docs/hub/security-pickle), [picklescan](https://github.com/mmaitre314/picklescan) |
| Protect AI Guardian | Third-party scan of public repos: pickle, Keras Lambda and other format exploits | [HF docs](https://huggingface.co/docs/hub/security-protectai) |
| JFrog | Third-party scan; parses embedded code to cut false positives | [HF docs](https://huggingface.co/docs/hub/security-jfrog) |
| VirusTotal (October 2025) | Hash lookup against VirusTotal; no file contents are sent, so it only knows files VirusTotal has already seen | [HF blog](https://huggingface.co/blog/virustotal) |
| Secrets (TruffleHog) | Every push; emails the owner about verified secrets | [HF docs](https://huggingface.co/docs/hub/security-secrets) |
| Trust signals | GPG-signed commits, safetensors, SOC 2 Type 2 | [HF security](https://huggingface.co/docs/hub/security) |

### The limits

- Hugging Face's own docs: the scan is "not 100% foolproof"; checking is the user's responsibility.
- **nullifAI** (ReversingLabs, February 2025): two models with a deliberately broken pickle got past picklescan and opened a reverse shell. [RL](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face)
- **Blocklist bypasses** (Checkmarx): `Bdb.run` and an asyncio gadget instead of `exec`. [CSO Online](https://www.csoonline.com/article/3819920/attackers-hide-malicious-code-in-hugging-face-ai-model-pickle-files.html)
- **Model Namespace Reuse** (Unit 42): a deleted model name is re-registered and pipelines that pull by name, including Azure AI Foundry and Vertex AI, get the attacker's model. Pin a revision and hash, not a name. [Unit 42](https://unit42.paloaltonetworks.com/model-namespace-reuse/)

### Other controls

| Control | Tools / standards |
|---|---|
| Cloud catalogues pre-vet | Azure AI Foundry scans its highest-visibility models for malware, CVEs and backdoors, with HiddenLayer Model Scanner on open models ([Microsoft](https://www.microsoft.com/en-us/security/blog/2025/03/04/securing-generative-ai-models-on-azure-ai-foundry/), [HiddenLayer](https://www.hiddenlayer.com/news/hiddenlayer-collaborates-with-microsoft-azure-ai-to-enhance-model-security)). Vertex AI Model Garden blocks models Hugging Face flags unsafe; suspicious ones are marked but can still be deployed ([Google](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-garden/explore-models)). Amazon Bedrock curates its catalogue. |
| Scan model files yourself | [ModelScan](https://github.com/protectai/modelscan), [fickling](https://github.com/trailofbits/fickling), [picklescan](https://github.com/mmaitre314/picklescan), HiddenLayer, JFrog |
| Data formats, never code | [safetensors](https://github.com/huggingface/safetensors) |
| Signing | [OpenSSF Model Signing v1.0](https://openssf.org/blog/2025/04/04/launch-of-model-signing-v1-0-openssf-ai-ml-working-group-secures-the-machine-learning-supply-chain/) (`pip install model-signing`, [Sigstore](https://github.com/sigstore/model-transparency)), Hugging Face signed commits |
| Provenance | [SLSA](https://slsa.dev) |
| AI-BOM | [CycloneDX ML-BOM](https://cyclonedx.org/capabilities/mlbom/), SPDX 3.0 AI profile, model cards |
| One internal registry | JFrog Artifactory / JFrog ML, a private Hugging Face organisation, cloud model registries |
| Supplier assurance | ISO/IEC 42001, SOC 2 |
| Reference | OWASP Agentic Top 10 ASI04 Agentic Supply Chain |

## LLM04 Data and model poisoning

Deck fix: know your sources, access control on training and RAG data, change control.

- **Classic you already run:** checksums and file integrity monitoring, signed commits, code review and change approval, RBAC on shares and buckets, regression tests in CI.
- **With an agent:** its memory is a source too. Anything it writes to memory or a knowledge base can poison the next run.

| Control | Managed / commercial | Open source |
|---|---|---|
| Model integrity and backdoor scan | HiddenLayer Model Scanner, Prisma AIRS (Protect AI Guardian), JFrog | ModelScan |
| Provenance of data and models | | OpenSSF Model Signing, SLSA, CycloneDX ML-BOM (datasets as components), dataset cards |
| Change control on sources | Git review and signed commits on RAG folders | [DVC](https://dvc.org), [lakeFS](https://lakefs.io) for versioned data |
| Catch drift after an update | Prisma AIRS red teaming | promptfoo and garak regression suites |
| Reference | MITRE ATLAS (poisoning), NIST AI 600-1, OWASP Agentic ASI06 Memory and Context Poisoning | |

## LLM05 Improper output handling

Deck fix: validate output, least privilege, encode for the destination, never pipe into a shell.

- **Classic you already run:** input and schema validation (JSON Schema, Pydantic), output encoding, parameterised SQL, CSP, SAST (CodeQL, Semgrep), DAST (Burp Suite, OWASP ZAP). This risk is mostly classic AppSec.
- **With an agent:** validate every tool call like an API request. The model fills in the arguments; check them against a schema and an allowlist before the tool runs.

| Control | Managed / commercial | Open source |
|---|---|---|
| Validate the output | | Guardrails AI validators, NeMo Guardrails output rails, LLM Guard (malicious URLs, code), LlamaFirewall CodeShield |
| Safe by construction | Parameterised SQL or an ORM, framework HTML auto-escaping, Content Security Policy, allowlists for rendered links and images (the ChatGPT markdown-image fix) | |
| Find unsafe sinks in code | GitHub Advanced Security (CodeQL), Semgrep | Semgrep Community Edition, promptfoo code scanning |
| Test | PortSwigger insecure output handling lab | promptfoo (SQL injection, XSS, shell injection plugins) |
| Reference | OWASP Top 10 (web), OWASP Agentic ASI05 Unexpected Code Execution | |

## LLM06 Excessive agency

Deck fix: least privilege, task-scoped tools, read-only by default, human approval, step and spend budgets.

- **Classic you already run:** IAM, service accounts and OAuth scopes, RBAC, PAM and just-in-time access, four-eyes approval, sandboxing, network segmentation and egress firewalls, SIEM and audit logs.
- **With an agent:** the agent is a new identity. It acts on behalf of the user, never with more rights, and it must never grant itself more: in CVE-2025-53773 Copilot edited its own settings to auto-approve. Permissions live where the agent cannot write.

| Control | Managed / commercial | Open source |
|---|---|---|
| Agent runtime guardrails | Lakera Guard (screens tool and MCP traffic), Prisma AIRS 2.0 agent defence | LlamaFirewall (AlignmentCheck), NeMo Guardrails |
| Scoped identities | Cloud IAM per tool, OAuth scopes, short-lived credentials from a vault | |
| Human approval | Approval steps in agent platforms | Human-in-the-loop interrupts in agent frameworks (for example LangGraph) |
| Test tool misuse | Prisma AIRS red teaming, Gandalf Agent Breaker | promptfoo agent plugins, PyRIT |
| Reference | OWASP Agentic Top 10 ASI02 Tool Misuse, ASI03 Identity and Privilege Abuse, ASI10 Rogue Agents; OWASP Non-Human Identities Top 10 | |

## LLM07 System prompt leakage

Deck fix: no secrets in the prompt, tools call APIs server-side, rules in code, output check for key-shaped strings.

- **Classic you already run:** secrets managers (Vault, Key Vault, Secrets Manager, OpenBao), secret scanning, server-side authorisation.
- **With an agent:** the system prompt is client-side code. Treat it like JavaScript in a browser: anyone who tries can read it.

| Control | Managed / commercial | Open source |
|---|---|---|
| Secrets out of the prompt | HashiCorp Vault, Azure Key Vault, AWS Secrets Manager | [OpenBao](https://openbao.org) |
| Catch key-shaped output | Lakera Guard, Google Model Armor, AWS Bedrock Guardrails | LLM Guard Secrets scanner |
| Stop secrets before they ship | GitHub secret scanning and push protection | TruffleHog, Gitleaks |
| Test extraction | Gandalf (the whole game is prompt extraction) | promptfoo prompt-extraction plugin, garak |

## LLM08 Vector and embedding weaknesses

Deck fix: permission-aware retrieval that filters before ranking, sanitise at ingestion, track source and owner of each chunk.

- **Classic you already run:** row-level security, ABAC, tenant isolation, antivirus and content scanning on upload, data catalogue and retention, authorisation tests (IDOR, BOLA).
- **With an agent:** retrieval runs as the user, not as the agent. A service account that can read every tenant turns one prompt into a cross-tenant leak.

| Control | Managed / commercial | Open source |
|---|---|---|
| Permission-aware retrieval | Azure AI Search security filters, Pinecone namespaces and metadata filters | Weaviate multi-tenancy, pgvector with Postgres row-level security |
| Screen documents at ingestion | Azure Prompt Shields (document attacks), Lakera Guard (RAG data) | LLM Guard input scanners, Llama Prompt Guard 2 |
| Source and owner per chunk | Metadata on every chunk in the vector store; delete by source | |
| Test | PortSwigger indirect prompt injection lab | promptfoo RAG poisoning and cross-tenant plugins |
| Reference | OWASP Agentic ASI06 Memory and Context Poisoning | |

## LLM09 Misinformation

Deck fix: answer from sources with quotes, check the quotes, no source means no answer, humans who check.

- **Classic you already run:** four-eyes review and editorial sign-off, QA and acceptance tests, audit trails, legal review of what you publish.
- **With an agent:** a wrong answer becomes a wrong action. No source, no action; a human signs off high-impact steps.

| Control | Managed / commercial | Open source |
|---|---|---|
| Grounding checks | AWS Bedrock Guardrails contextual grounding check, Azure AI Content Safety groundedness detection | NeMo Guardrails fact-checking rails |
| Evaluate before release | Giskard, Promptfoo | [Ragas](https://github.com/explodinggradients/ragas), Giskard, promptfoo |
| Show sources, human review | Process: cite the source in the answer, review high-impact answers | |
| Reference | NIST AI 600-1 (confabulation), Air Canada: the company owns the output | |

## LLM10 Unbounded consumption

Deck fix: input caps, `max_tokens`, per-user rate limits, token and cost budgets, timeouts.

- **Classic you already run:** API gateway rate limiting, WAF and DDoS protection, cloud budgets and billing alerts, timeouts and circuit breakers, load tests (k6, Locust, JMeter).
- **With an agent:** cap steps and tool calls, not only requests. One request can loop through hundreds of model and tool calls; budget per task.

| Control | Managed / commercial | Open source |
|---|---|---|
| Rate limits and token budgets | Azure API Management GenAI gateway (token-limit policy), Cloudflare AI Gateway, Kong AI Gateway | [LiteLLM](https://github.com/BerriAI/litellm) proxy (per-key budgets) |
| Quotas, cost and alerts | Provider quotas, cloud budget alerts, Datadog LLM Observability | [Langfuse](https://github.com/langfuse/langfuse) |
| Extraction (model inversion) | Rate limits plus alerts on bulk querying per key | |
| Load test | | k6, Locust |

---

## Which tool covers which risk

| Tool / service | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Lakera Guard (Check Point) | ● | ● | | | ● | ● | ● | ● | | |
| Azure AI Content Safety | ● | | | | | | | ● | ● | |
| AWS Bedrock Guardrails | ● | ● | | | | | ● | | ● | |
| Google Model Armor | ● | ● | | | | | ● | | | |
| Prisma AIRS (Protect AI) | ● | ● | ● | ● | | ● | | | | |
| NeMo Guardrails | ● | | | | ● | ● | | | ● | |
| LLM Guard | ● | ● | | | ● | | ● | ● | | |
| Llama Prompt Guard 2 / LlamaFirewall | ● | | | | ● | ● | | ● | | |
| Presidio | | ● | | | | | | | | |
| TruffleHog / Gitleaks | | ● | | | | | ● | | | |
| Hugging Face Hub scanning | | | ● | ● | | | | | | |
| ModelScan / fickling / picklescan | | | ● | ● | | | | | | |
| HiddenLayer / JFrog | | | ● | ● | | | | | | |
| OpenSSF Model Signing / SLSA / ML-BOM | | | ● | ● | | | | | | |
| LiteLLM / APIM / Kong / Cloudflare AI Gateway | | | | | | | | | | ● |
| promptfoo / garak / PyRIT | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |

The mapping is our reading of what each product does, not vendor claims. Check a row against the OWASP Solutions Landscape before you rely on it.

## The six controls, with tools

| Control (deck) | Risks | Tools |
|---|---|---|
| AI gateway | 01, 02, 05, 07, 10 | Lakera Guard, Prompt Shields, Bedrock Guardrails, Model Armor, LLM Guard, NeMo Guardrails; LiteLLM or APIM for budgets |
| Know your sources | 03, 04, 08 | Hugging Face scanning, ModelScan, Model Signing, SLSA, ML-BOM, one internal registry |
| Access and least privilege | 02, 04, 06, 08 | Cloud IAM, Vault, vector-store filters, LlamaFirewall |
| Test like an attacker | all | promptfoo, garak, PyRIT, Gandalf, PortSwigger |
| Security posture | the basics | Prisma AIRS, Cisco AI Defense, your normal AppSec tools |
| Humans who check | 06, 09 | Approval steps, grounding checks, human review |

## Frameworks and process

- **OWASP GenAI Security Project:** [Solutions Landscape](https://genai.owasp.org/ai-security-solutions-landscape/), [Top 10 for Agentic Applications 2026](https://genai.owasp.org/download/52117/) (ASI01 to ASI10).
- **MITRE ATLAS:** ATT&CK-style catalogue of attacks on AI systems, with case studies including Slack AI.
- **NIST AI RMF** and **NIST AI 600-1** (Generative AI profile).
- **ISO/IEC 42001** (AI management system), **EU AI Act**, **Google SAIF**.
