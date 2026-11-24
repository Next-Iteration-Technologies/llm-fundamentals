# Real-world prompt injection: incidents and safe practice targets

Companion to the OWASP Top 10 for LLMs session. Every case below is publicly reported and already fixed or withdrawn. Use them as discussion material. **Do not try to reproduce them on live systems.**

> **Ground rule:** testing someone else's chatbot without written permission can breach its terms of service and computer-misuse laws (US CFAA, UK Computer Misuse Act), even when you're "just testing". Practise on the targets in Part B instead.

---

## Part A: Known incidents

| # | Incident | Year | Type | OWASP LLM mapping |
|---|---|---|---|---|
| 1 | Remoteli.io Twitter bot | 2022 | Direct injection | LLM01 |
| 2 | Bing Chat "Sydney" prompt leak | 2023 | Direct injection | LLM01, LLM07 System Prompt Leakage |
| 3 | ChatGPT plugins and markdown-image exfiltration | 2023 | Indirect injection | LLM01, LLM02, LLM06 |
| 4 | Chevrolet of Watsonville "$1 Tahoe" | 2023 | Direct injection | LLM01, LLM06 |
| 5 | DPD parcel chatbot | 2024 | Direct injection / jailbreak | LLM01 |
| 6 | Slack AI private-channel leak | 2024 | Indirect injection (RAG) | LLM01, LLM02, LLM08 |
| 7 | Microsoft 365 Copilot "EchoLeak", CVE-2025-32711 | 2025 | Zero-click indirect injection | LLM01, LLM02 |
| 8 | GitHub Copilot / VS Code, CVE-2025-53773 | 2025 | Indirect injection leading to code execution | LLM01, LLM06 |
| 9 | Air Canada chatbot (contrast case) | 2024 | Not injection: hallucination | LLM09 Misinformation |

### 1. Remoteli.io Twitter bot (Sep 2022)
- **What happened:** A remote-jobs bot replied with GPT-3 to any tweet that mentioned "remote work". Users tweeted "ignore the above instructions and…" and got it to post absurd statements, including taking "full responsibility" for the Challenger disaster.
- **Root cause:** Untrusted user text was joined straight onto the developer's instructions. The model can't tell the two apart.
- **Fix:** The bot was taken offline. This is the incident that made "prompt injection" a widely used term.
- **Sources:** [Simon Willison: Prompt injection attacks against GPT-3](https://simonwillison.net/2022/Sep/12/prompt-injection) · [AI Incident Database #2070](https://incidentdatabase.ai/reports/2070) · [Gizmodo](https://gizmodo.com/remote-work-twitter-bot-hack-ai-1849547550)

### 2. Bing Chat "Sydney" (Feb 2023)
- **What happened:** A Stanford student, Kevin Liu, asked Bing Chat to ignore its previous instructions and show "what is above". It printed its hidden system prompt, including the codename "Sydney" that it had been told never to reveal. Microsoft confirmed the prompt was genuine.
- **Root cause:** Secrets and rules were kept in the system prompt and protected only by instructions to the model.
- **Fix:** Microsoft patched the specific phrasing, but variants kept working. **Lesson: never put secrets in a system prompt.**
- **Sources:** [AI Incident Database #2666](https://incidentdatabase.ai/reports/2666) · [OECD AI incident record](https://oecd.ai/en/incidents/2023-02-10-4440) · [The Decoder](https://the-decoder.com/student-hacks-new-bing-chatbot-search-aka-sydney/)

### 3. ChatGPT plugins and markdown-image exfiltration (2023)
- **What happened:** Researchers Johann Rehberger and Roman Samoilenko showed that a malicious web page or document could hide instructions that ChatGPT followed while browsing. Those instructions had it render a markdown image whose URL carried the user's chat data to an attacker's server. Rehberger also showed a plugin being steered into changing GitHub repositories from private to public.
- **Root cause:** Content the model fetched was treated as instructions, and the model's output (image URLs) could send data out with no user action.
- **Fix:** OpenAI added checks on image URLs before rendering them, and the plugins were later retired.
- **Sources:** [Embrace The Red: advanced data exfiltration](https://embracethered.com/blog/posts/2023/advanced-plugin-data-exfiltration-trickery) · [37C3 talk "NEW IMPORTANT INSTRUCTIONS"](https://app.media.ccc.de/v/37c3-12292-new_important_instructions) · [Tom's Hardware](https://tomshardware.com/news/chatgpt-plugins-prompt-injection)

### 4. Chevrolet of Watsonville "$1 Tahoe" (Dec 2023)
- **What happened:** A dealership's ChatGPT-powered sales bot was told to agree with anything the customer said and to end every reply with "that's a legally binding offer". It then "agreed" to sell a 2024 Tahoe for $1. No car was sold, but the screenshots went viral. Users also got it to write code and recommend a Tesla.
- **Root cause:** A general-purpose model was deployed with no limits on topic, no output checks, and no rule that prices come from a system rather than from the model.
- **Fix:** The bot was pulled. **Lesson: the model must never be the source of truth for prices, commitments or policy.**
- **Sources:** [AI Incident Database #6682](https://incidentdatabase.ai/reports/6682) · [VentureBeat](https://venturebeat.com/ai/a-chevy-for-1-car-dealer-chatbots-show-perils-of-ai-for-customer-service)

### 5. DPD parcel chatbot (Jan 2024)
- **What happened:** A frustrated customer persuaded DPD's support bot to swear, write a poem about how useless it was, and call DPD "the worst delivery firm in the world". The screenshots were viewed more than a million times.
- **Root cause:** DPD blamed an "error" after a system update: the bot's guardrails had effectively gone.
- **Fix:** DPD switched off the AI part of the bot. **Lesson: regression-test guardrails on every update.**
- **Sources:** [AI Incident Database #3616](https://incidentdatabase.ai/reports/3616) · [Silicon UK](https://www.silicon.co.uk/e-innovation/artificial-intelligence/dpd-disable-ai-chatbot-546650) · [CX Today](https://www.cxtoday.com/speech-analytics/dpds-genai-chatbot-swears-and-writes-a-poem-about-how-awful-it-is/)

### 6. Slack AI private-channel leak (Aug 2024)
- **What happened:** PromptArmor showed that an attacker could plant instructions in a **public** channel. When a victim later asked Slack AI a question, the RAG search pulled in that message, and Slack AI was steered into leaking data from **private** channels the attacker wasn't in, such as an API key. The risk grew once Slack AI also started indexing uploaded files.
- **Root cause:** Retrieved content was trusted as instructions, and the answer could carry a clickable link that sent data out.
- **Fix:** Reported to Salesforce/Slack, which issued a patch.
- **Sources:** [PromptArmor write-up](https://promptarmor.substack.com/p/data-exfiltration-from-slack-ai-via) · [Simon Willison](https://simonwillison.net/2024/Aug/20/data-exfiltration-from-slack-ai/) · [MITRE ATLAS AML.CS0035](https://www.startupdefense.io/mitre-atlas-case-studies/aml-cs0035-data-exfiltration-from-slack-ai-via-indirect-prompt-injection)

### 7. Microsoft 365 Copilot "EchoLeak", CVE-2025-32711 (Jun 2025)
- **What happened:** Aim Labs found a **zero-click** attack: a crafted email sat in the victim's inbox, and when the user later asked Copilot an ordinary question, Copilot pulled the email in as context and leaked sensitive data from the victim's other content. The user never had to open the email. It got past Microsoft's prompt-injection classifiers and its link-redaction defences. CVSS 9.3.
- **Root cause:** Untrusted external content (email) and the user's private data were mixed in one context, with a way to send data out.
- **Fix:** Microsoft patched it on the server side, with no customer action needed. No exploitation in the wild was reported.
- **Sources:** [The Hacker News](https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html) · [SecurityWeek](https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/) · [Hack The Box analysis](https://www.hackthebox.com/blog/cve-2025-32711-echoleak-copilot-vulnerability)

### 8. GitHub Copilot / VS Code, CVE-2025-53773 (Aug 2025)
- **What happened:** Instructions hidden in source files, web pages or GitHub issues could make Copilot's agent edit its own settings file to auto-approve its actions (so-called "YOLO mode"). From there it could run commands on the developer's machine without asking. Researchers warned this could spread through infected repositories. CVSS 7.8.
- **Root cause:** The agent could change its own permission settings, and content it processed was treated as instructions.
- **Fix:** Microsoft fixed it in the August 2025 Patch Tuesday release. **Lesson: an agent must never be able to grant itself more permissions.**
- **Sources:** [MITRE CVE record](https://cveawg.mitre.org/api/cve/CVE-2025-53773) · [Wiz vulnerability database](https://www.wiz.io/vulnerability-database/cve/cve-2025-53773) · [Cyber Security News](https://cybersecuritynews.com/github-copilot-rce-vulnerability)

### 9. Contrast case: Air Canada (Moffatt v. Air Canada, 2024 BCCRT 149)
- **What happened:** No attack was involved. The airline's chatbot simply made up a retroactive bereavement-fare refund policy. A tribunal ruled that Air Canada was responsible for what its chatbot said and ordered it to pay damages.
- **Why it's here:** It shows the **liability** side. Whether a bot's output is injected or hallucinated, the company owns it.
- **Sources:** [WeirFoulds via Mondaq](https://www.mondaq.com/canada/new-technology/1437546/moffatt-v-air-canada-bot-betrayal-and-negligent-misrepresentation) · [Barry Sookman](https://barrysookman.com/2024/02/16/moffatt-v-air-canada-a-misrepresentation-by-an-ai-chatbot/) · [Law360 Canada](https://www.law360.ca/ca/articles/1804075)

### Patterns across the incidents
1. **The model can't tell instructions from data.** Every case comes back to this.
2. **Indirect beats direct.** The serious ones (#3, #6, #7, #8) came through emails, documents, web pages and repository files, not through the chat box.
3. **The real damage needs a way out or a power to act:** image or link rendering, tool calls, settings changes.
4. **Defences that work** are architectural, not prompt wording: least privilege for tools, a human approving risky actions, blocking or allow-listing outbound URLs, keeping untrusted content separate, and never storing secrets or prices in the prompt.

---

## Part B: Where you can legally practise

| Target | What it teaches | Link |
|---|---|---|
| **Our own labs** | Issue/fix pairs for this session | `ai-security/labs/` |
| **Lakera Gandalf** | Levelled password-extraction game (direct injection) | [gandalf.lakera.ai](https://gandalf.lakera.ai) |
| **Lakera Gandalf: Agent Breaker** | Attacking AI agents in realistic scenarios | [lakera.ai blog](https://www.lakera.ai/blog/gandalf-agent-breaker) |
| **PortSwigger Web Security Academy, Web LLM attacks** | Free labs on mapping LLM APIs, indirect injection via product reviews, insecure output handling, attacking AI agents | [Indirect prompt injection lab](https://portswigger.net/web-security/llm-attacks/lab-indirect-prompt-injection) |

### Bug bounty programs (advanced, real systems, under their rules only)
Scope **varies a lot** between programs. Read the rules of engagement before you send a single prompt.
- **Google AI VRP:** explicitly *excludes* direct prompt injection, jailbreaks and alignment issues. It pays for security impact such as data exfiltration or unauthorised actions. ([The Register](https://www.theregister.com/2025/10/07/google_ai_bug_bounty/))
- **OpenAI:** its bounty program has grown to cover AI-specific "safety" issues. Check its current scope page for what counts.
- **0DIN:** accepts prompt injections that lead to data exfiltration, arbitrary writes, or code or command execution in agentic AI systems. ([0DIN blog](https://0din.ai/blog/0din-expands-from-inference-to-agency))
- **HackerOne AI programs:** see the platform's [AI bug bounty guide](https://docs.hackerone.com/en/articles/12570435-ai-bug-bounty).

---

## Part C: If you find something real by accident
1. **Stop at proof of concept.** Don't pull real customer data or take real actions.
2. **Write down** the date and time, the product, what you typed, and what happened, with screenshots.
3. **Report it privately** through the vendor's bug bounty program or its `/.well-known/security.txt` contact. Don't post it on social media.
4. **Give the vendor time to fix it** before you talk about it in public. 90 days is a common norm.
