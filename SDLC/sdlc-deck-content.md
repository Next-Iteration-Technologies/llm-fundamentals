# SDLC: From Idea to Done – Deck Content

> Source content for building the presentation. Each slide has **On slide** (what the audience sees) and **Speaker notes** (what the trainer says).
> Running example throughout: **LoDA Chatbot** – a chatbot for the LoDA archival platform (based on `LoDA_Chatbot_Architecture`).
> Estimation: **T-shirt sizes for epics**, **story points for stories**.

---

## Session Plan

| Part | Block | Duration |
|---|---|---|
| A | Concepts (Sections 1–7) | ~2 h |
| B | Lab 1 – Show & Tell: Idea → Epic Map | 30 min |
| B | Lab 2 – Epic Creation | 45 min |
| B | Lab 3 – Story Creation | 60 min |
| B | Lab 4 – Dev Cycle: Plan → Code → Review | 90 min |
| – | Wrap-up & Retro | 15 min |

Concept timings:

| # | Section | Duration |
|---|---|---|
| 0 | Opening & the running example | 10 min |
| 1 | What is SDLC | 10 min |
| 2 | SDLC types: Waterfall vs Agile | 20 min |
| 3 | Agile end to end: Inception, Epic Map, Estimation | 25 min |
| 4 | Epic | 15 min |
| 5 | Story & INVEST | 20 min |
| 6 | Dev cycle: Plan → Code → Review | 10 min |
| 7 | Sprints & Milestones | 10 min |

---

# Part A – Concepts

## Section 0 – Opening

### Slide 0.1 – Title
**On slide**
- SDLC: From Idea to Done
- Traditional foundations, Agile in practice, AI-enabled delivery
- Running example: LoDA Chatbot

**Speaker notes**
Today we walk one real product idea from a rough idea all the way to reviewed code. First we learn the classic SDLC vocabulary, then we do it hands-on with AI skills – but the thinking stays ours.

### Slide 0.2 – Agenda
**On slide**
1. What is SDLC
2. SDLC types – Waterfall & Agile
3. Agile end to end – Inception, Epic Map, Estimation
4. Epic
5. Story & INVEST
6. Dev cycle – Plan → Code → Review
7. Sprints & Milestones
8. Hands-on Labs 1–4

**Speaker notes**
The first half gives you the language. The second half is four labs, each producing the input for the next one.

### Slide 0.3 – The Running Example: The Problem
**On slide**
- LoDA archival platform – departments archive and retrieve business documents
- The web client answers easy questions. The rest still reaches engineers:
  - "Where is invoice 1234?"
  - "Find contract 7001"
  - "Platform shows 1.2M – we had 2M"
  - "Who can see HR, and why?"
  - "Did the migration finish?"
- Hours per year still reaching engineers:
  - Reports on request – 2,XXX h
  - Issues & errors – 1,XXX h
  - Export reruns – 1,XXX h

**Speaker notes**
This is the pain. Engineers spend thousands of hours a year answering routine questions. The idea: a chatbot that answers these questions safely, using the archive itself. Fill in the real hour figures before the session.

### Slide 0.4 – The Idea in One Line
**On slide**
> "Let department users ask the archive in plain language – and get a checked, permitted, traceable answer."

- Persona: **Priya** (Finance user)
- Counter-persona: **Arun** (tries to see what he shouldn't)

**Speaker notes**
Keep these two names in mind. Priya is the user we build for. Arun is the reason we need authentication, authorization and guardrails. Every section today comes back to them.

---

## Section 1 – What is SDLC

### Slide 1.1 – Definition
**On slide**
- **SDLC – Software Development Life Cycle**: a structured process to plan, build, test, deliver and maintain software
- Goal: the right product, built right, delivered predictably

**Speaker notes**
SDLC is not a tool or a document template. It is the agreed way a team turns an idea into working software – who does what, in what order, and how we know it is done.

### Slide 1.2 – Why SDLC Matters
**On slide**
| Without SDLC | With SDLC |
|---|---|
| Unclear requirements | Shared understanding |
| Surprise delays | Predictable delivery |
| Late defects | Quality built in |
| "Who decided this?" | Traceability |
| Hero developers | Repeatable team process |

**Speaker notes**
Ask the room: who has worked on a project where nobody knew why a feature existed? SDLC gives us traceability from idea to code.

### Slide 1.3 – The Phases
**On slide**
1. **Requirements** – what problem, for whom
2. **Analysis** – feasibility, scope, risks
3. **Design** – architecture, interfaces, data
4. **Implementation** – write the code
5. **Testing** – verify it works as required
6. **Deployment** – release to users
7. **Maintenance** – fix, improve, operate

**Speaker notes**
Every SDLC model has these phases. What changes between models is the order, how big each step is, and how often we loop.

### Slide 1.4 – Phases Applied to LoDA Chatbot
**On slide**
| Phase | LoDA Chatbot example | Artifact |
|---|---|---|
| Requirements | "Priya must find invoice 1234 without an engineer" | Vision / BRD |
| Analysis | Which questions are frequent? Which data may the bot see? | Feasibility, risk list |
| Design | Chat UI, agent, tools, MCP server, login, guardrails | Architecture diagram |
| Implementation | `search_document` tool, agent loop | Code, PRs |
| Testing | Found / not found / no permission cases | Test cases, reports |
| Deployment | Pilot with Finance department | Release notes |
| Maintenance | New known issues, model updates | Backlog, incidents |

**Speaker notes**
Same phases, our example. Notice how each phase produces an artifact the next phase consumes.

### Slide 1.5 – Roles
**On slide**
| Role | Owns |
|---|---|
| Product Owner (PO) | Vision, priorities, acceptance |
| Business Analyst (BA) | Requirements, stories |
| Architect | Solution design, NFRs |
| Developer | Plan, code, unit tests |
| QA / Tester | Test strategy, verification |
| Scrum Master | Process, impediments |
| Release / Ops | Deployment, operations |

**Speaker notes**
In small teams one person wears several hats. With AI, the roles stay – the AI assists each role, it does not replace accountability.

---

## Section 2 – SDLC Types

### Slide 2.1 – Overview of SDLC Models
**On slide**
- **Waterfall** – sequential, phase by phase
- **V-Model** – waterfall with a test phase mirrored to each design phase
- **Iterative / Incremental** – build in pieces, refine each round
- **Spiral** – risk-driven iterations
- **Agile** (Scrum, Kanban) – short cycles, working software early, embrace change

Today's focus: **Waterfall** and **Agile**.

**Speaker notes**
Mention the others briefly so people know they exist. V-Model is still common in regulated and automotive contexts.

### Slide 2.2 – Waterfall
**On slide**
```
Requirements → Analysis → Design → Implementation → Testing → Deployment → Maintenance
```
- Each phase completes and is signed off before the next starts
- Heavy upfront documentation
- Change after sign-off = change request

**Speaker notes**
Waterfall assumes requirements are known and stable. It's like building a bridge: you don't change the design once concrete is poured.

### Slide 2.3 – Waterfall: LoDA Chatbot Timeline
**On slide**
| Phase | Duration | Output |
|---|---|---|
| Requirements | 4 weeks | Full BRD for all 12 capabilities |
| Analysis & Design | 6 weeks | Complete architecture and specs |
| Implementation | 12 weeks | Entire chatbot built |
| Testing | 6 weeks | SIT, UAT |
| Deployment | 2 weeks | Big-bang go-live |
| **Total** | **~30 weeks** | First user feedback in week ~28 |

**Speaker notes**
Priya sees the chatbot for the first time after about seven months. If we misunderstood her main question, we find out at UAT – the most expensive moment.

### Slide 2.4 – Waterfall: Strengths & Pain Points
**On slide**
| Strengths | Pain points |
|---|---|
| Clear scope and plan | Late feedback |
| Easy to manage contracts | Change is expensive |
| Strong documentation | Testing squeezed at the end |
| Fits stable, regulated work | Risk discovered late |
| | Handoffs lose context |

**Speaker notes**
Waterfall is not "bad". It fits when requirements truly are fixed. An AI chatbot is the opposite – we learn what users ask only once they use it.

### Slide 2.5 – Agile
**On slide**
- Deliver working software in **short iterations** (sprints, typically 2 weeks)
- **Agile Manifesto** values:
  - Individuals and interactions over processes and tools
  - Working software over comprehensive documentation
  - Customer collaboration over contract negotiation
  - Responding to change over following a plan
- Frameworks: **Scrum** (sprints, roles, ceremonies), **Kanban** (flow, WIP limits)

**Speaker notes**
"Over" doesn't mean "instead of". We still document and plan – just enough, just in time.

### Slide 2.6 – Agile: LoDA Chatbot Timeline
**On slide**
| When | Delivered | Feedback |
|---|---|---|
| Sprint 1–2 | Chat + `search_document` on test data | Internal demo |
| Sprint 3–4 | Knowledge lookup, upload status | Priya tries it |
| Sprint 5–8 | Login, permissions, guardrails | Finance pilot |
| Sprint 9–12 | Gateway, PII redaction, logging, edge | All departments |

First user feedback: **week ~4** instead of week ~28.

**Speaker notes**
Same product, same total effort roughly – but value and learning arrive early, and we can change priorities every sprint.

### Slide 2.7 – Waterfall vs Agile
**On slide**
| Aspect | Waterfall | Agile |
|---|---|---|
| Planning | Upfront, complete | Rolling, just in time |
| Delivery | Once at the end | Every sprint |
| Change | Change request | Welcome, reprioritise |
| Feedback | Late (UAT) | Continuous (sprint review) |
| Documentation | Heavy | Lightweight, living |
| Risk | Discovered late | Discovered early |
| Best for | Stable, fixed scope | Uncertain, evolving scope |

**Speaker notes**
Ask: which fits the LoDA chatbot better and why? Expected answer: Agile – the questions users ask and the risks (like prompt injection) only show up when people use it.

---

## Section 3 – Agile End to End

### Slide 3.1 – The Agile Flow
**On slide**
```
Inception → Epic Map → High-level Estimation → Release Plan (Milestones)
   → Epics → Stories → Sprint Planning → Plan → Code → Review → Test → Done
```

**Speaker notes**
This is the map for the rest of the day. Inception sets direction, the epic map shows the whole product, estimation and milestones make it plannable, and sprints deliver it story by story.

### Slide 3.2 – Inception: What & Why
**On slide**
- A short kick-off phase (days, not months) to align on **why**, **what** and **how we measure success**
- Focus on **outcomes**, not outputs
  - Output: "a chatbot is deployed"
  - Outcome: "engineer hours spent on routine archive questions drop by 50%"
- Inception produces: vision, outcomes & metrics, personas, scope / out-of-scope, risks, epic map, rough estimate

**Speaker notes**
A team that ships every output but changes no outcome has failed. Inception forces us to agree what success looks like before we write code.

### Slide 3.3 – Inception: LoDA Chatbot Vision
**On slide**
- **Vision:** Department users get checked, permitted, traceable answers from the archive – without waiting for an engineer.
- **Target users:** department users (Finance, HR, Legal), support engineers
- **Outcomes & metrics:**
  | Outcome | Metric | Target |
  |---|---|---|
  | Fewer routine tickets | Engineer hours on routine questions | −50% in 6 months |
  | Faster answers | Time to answer "where is document X" | < 10 s (from hours) |
  | Safe answers | Unauthorised document disclosures | 0 |
  | Trust | Answers with a source / link | 100% |
- **In scope:** find documents, access requests, upload status, known-issue fixes, retention info
- **Out of scope (v1):** editing/deleting documents, bulk export, non-archive questions

**Speaker notes**
Targets are illustrative – the PO sets the real ones. Note the "0 unauthorised disclosures" outcome: it drives a whole set of epics later.

### Slide 3.4 – Inception: Risks & Assumptions
**On slide**
| Risk / assumption | Mitigation |
|---|---|
| Model gives confident wrong answers | Tools check the archive; answer with source |
| Users impersonate others (Arun) | Login with Entra ID |
| Bot shows documents user may not see | Authorization on every tool call |
| Prompt injection via document titles | Guardrails on tool results |
| PII sent to model / logs | PII redaction, model gateway |
| Cost spikes from scripts | Rate limits, edge layer |

**Speaker notes**
Every risk here becomes an epic. That is how inception feeds the epic map.

### Slide 3.5 – What is an Epic Map
**On slide**
- A visual map of **all epics** of the product, arranged by **user journey or capability** (left → right) and **priority / release** (top → bottom)
- Shows the **whole product at a glance**
- Used to slice **releases / milestones** horizontally

**Speaker notes**
Similar to a story map, but one level higher. Teams put sticky notes on a wall: capabilities across, releases down. Draw a horizontal line – everything above it is the MVP.

### Slide 3.6 – LoDA Chatbot Epic Map
**On slide**
| # | Epic | Capability area | Milestone |
|---|---|---|---|
| E1 | Chat foundation – Chat UI + API + one model | Experience | MVP |
| E2 | Archive tools & agent loop – search, access, uploads | Core answers | MVP |
| E3 | Knowledge lookup – known issues & fixes | Core answers | MVP |
| E4 | Conversation & session store – chats, ticket state | Experience | Pilot |
| E5 | MCP server – tools wired once, reusable | Platform | Pilot |
| E6 | Authentication – login with Entra ID | Security | Pilot |
| E7 | Authorization – checked on every call | Security | Pilot |
| E8 | Guardrails – scope, injection, hand-off | Security | Pilot |
| E9 | PII redaction – mask before model | Privacy | Pilot |
| E10 | Model gateway – Nexus or local model | Platform | GA |
| E11 | Observability – logging, traces, evaluation, cost | Operations | GA |
| E12 | Edge layer – WAF, rate limits | Operations | GA |

Visual layout (columns = capability, rows = milestone):

| Milestone | Experience | Core answers | Security & Privacy | Platform & Ops |
|---|---|---|---|---|
| **MVP** | E1 | E2, E3 | – | – |
| **Pilot** | E4 | – | E6, E7, E8, E9 | E5 |
| **GA** | – | – | – | E10, E11, E12 |

**Speaker notes**
The MVP proves value on test data. The Pilot puts real Finance users on it – that's why all the security and privacy epics must be done before the pilot, not after. GA hardens it for every department.

### Slide 3.7 – High-level Estimation: Why
**On slide**
- Goal: **roughly** how big, how long, how many people – not exact
- Used for: prioritisation, release planning, funding decisions
- Estimate **relative size**, not hours
- Expect a **range** and a **confidence level**

**Speaker notes**
At epic level we know too little for precise estimates. Precision is fake at this stage – a range with confidence is honest.

### Slide 3.8 – Estimation Techniques
**On slide**
| Level | Technique | Scale |
|---|---|---|
| Epic | **T-shirt sizing** | XS, S, M, L, XL |
| Story | **Story points** (Planning Poker) | 1, 2, 3, 5, 8, 13 (Fibonacci) |

T-shirt guide (2-week sprints, one team):
| Size | Rough effort |
|---|---|
| XS | < ½ sprint |
| S | ~1 sprint |
| M | 1–2 sprints |
| L | 2–3 sprints |
| XL | > 3 sprints → split it |

Story points measure **complexity + effort + uncertainty**, relative to a reference story.

**Speaker notes**
T-shirts are fast for a room full of people looking at 12 epics. Story points come later, when the team breaks an epic into stories. An XL epic is a signal to split, not a number to plan with.

### Slide 3.9 – LoDA Chatbot: High-level Estimate
**On slide**
| Epic | Size | Sprints | Confidence |
|---|---|---|---|
| E1 Chat foundation | S | 1 | High |
| E2 Archive tools & agent loop | L | 2–3 | Medium |
| E3 Knowledge lookup | M | 1–2 | Medium |
| E4 Session store | M | 1–2 | High |
| E5 MCP server | M | 1–2 | Medium |
| E6 Authentication | S | 1 | High |
| E7 Authorization | L | 2–3 | Low |
| E8 Guardrails | L | 2–3 | Low |
| E9 PII redaction | M | 1–2 | Medium |
| E10 Model gateway | M | 1–2 | Medium |
| E11 Observability | M | 1–2 | Medium |
| E12 Edge layer | S | 1 | High |

Rough total: **~15–24 sprint-team units** → with 2 teams in parallel ≈ **8–12 sprints**.

**Speaker notes**
Low confidence on authorization and guardrails – these are new territory for most teams. Flag them as risks and plan a spike early.

---

## Section 4 – Epic

### Slide 4.1 – What is an Epic
**On slide**
- A **large body of work** that delivers a clear business outcome
- Too big for one sprint – **broken down into stories**
- Typically spans several sprints; can span teams
- Hierarchy:
  ```
  Initiative / Theme → Epic → Story → Task
  ```

**Speaker notes**
An epic answers "what capability do we deliver and why". Stories answer "what does a user get in this sprint".

### Slide 4.2 – Why Epics Matter
**On slide**
- **Alignment** – one shared description of the outcome
- **Prioritisation** – compare and order big chunks of value
- **Roadmap & funding** – plan milestones and budget
- **Traceability** – idea → epic → story → commit → test
- **Scope control** – clear in / out of scope

**Speaker notes**
Without epics, the backlog becomes 300 unrelated stories and nobody can see the product anymore.

### Slide 4.3 – Anatomy of a Good Epic
**On slide**
| Section | Content |
|---|---|
| Title | Short, outcome-oriented |
| Problem / Context | Why we need it |
| Outcome & success metrics | How we measure it |
| Users / personas | Who benefits |
| Scope / Out of scope | Boundaries |
| Epic acceptance criteria | When is the epic done |
| NFRs | Performance, security, privacy, availability |
| Dependencies & risks | Other epics, systems, teams |
| Size | T-shirt |
| Milestone | MVP / Pilot / GA |

**Speaker notes**
This is also the structure the `epic-creation` skill produces in Lab 2.

### Slide 4.4 – Example Epic: E2 Archive Tools & Agent Loop
**On slide**
- **Title:** Archive tools & agent loop – answer archive questions with checked data
- **Problem:** The bare model guesses ("invoice 1234 is in folder X") – it cannot see the archive.
- **Outcome:** Users get answers that are verified against the LoDA platform, with a source/link.
- **Users:** Department users (Priya), support engineers
- **In scope:** agent loop; tools `search_document`, `request_access`, `get_upload_status`, `get_retention`
- **Out of scope:** editing/deleting documents, bulk export, authorization (E7)
- **Epic acceptance criteria:**
  - Every answer about a document is based on a tool result, never a guess
  - Each answer includes a source (document location / link / status)
  - When no tool returns data, the bot says so explicitly
- **NFRs:** p95 answer time < 5 s; tools are read-only except `request_access`; no PII in logs
- **Dependencies:** LoDA platform APIs; E1 Chat foundation
- **Risks:** platform API latency; ambiguous user questions
- **Size:** L | **Milestone:** MVP

**Speaker notes**
This is the epic we use in all labs. Notice "authorization" is explicitly out of scope here – it has its own epic, E7. Clear boundaries prevent scope creep.

---

## Section 5 – Story & INVEST

### Slide 5.1 – What is a User Story
**On slide**
- The **smallest unit of user value** deliverable in one sprint
- Format:
  > **As a** <persona> **I want** <capability> **so that** <benefit>
- A story is a **promise of a conversation**, not a full spec
- The 3 Cs: **Card** (short description), **Conversation** (discussion), **Confirmation** (acceptance criteria)

**Speaker notes**
The "so that" is the most important part – it tells us why, and lets the team find a simpler way to deliver the benefit.

### Slide 5.2 – INVEST
**On slide**
| Letter | Means | Check question |
|---|---|---|
| **I** – Independent | Can be built and released alone | Does it wait on another story? |
| **N** – Negotiable | Details open for discussion | Is it a contract or a conversation? |
| **V** – Valuable | Delivers value to a user/business | Who cares if we ship it? |
| **E** – Estimable | Team can size it | Do we know enough? |
| **S** – Small | Fits in one sprint | Can we finish it in < half a sprint? |
| **T** – Testable | Clear pass/fail criteria | How do we know it's done? |

**Speaker notes**
INVEST is a checklist, not a law. If a story fails "Estimable", you probably need a spike first.

### Slide 5.3 – Acceptance Criteria: Given / When / Then
**On slide**
```
Given <context / precondition>
When  <action>
Then  <expected outcome>
```
- Covers **happy path, edge cases, errors**
- Directly becomes **test cases**

**Speaker notes**
Good acceptance criteria are the bridge between the PO and QA. In Lab 4 we will generate tests straight from them.

### Slide 5.4 – Example Story: S2.1 Find a Document by ID
**On slide**
> **As a** department user (Priya)
> **I want** to ask the chatbot for a document by its ID
> **so that** I can find its location without raising a ticket to engineering.

**Acceptance criteria**
1. **Found**
   Given invoice 1234 exists in the archive
   When Priya asks "Where is invoice 1234?"
   Then the bot answers with the document's location and a link
2. **Not found**
   Given no document with ID 9999 exists
   When Priya asks "Where is invoice 9999?"
   Then the bot says it was not found and does not guess a location
3. **Ambiguous**
   Given IDs 1234 exist as both an invoice and a contract
   When Priya asks "Where is 1234?"
   Then the bot asks which document type she means
4. **Invalid input**
   Given Priya enters an ID with invalid characters
   When she asks the bot
   Then the bot explains the expected ID format
5. **Platform unavailable**
   Given the LoDA platform does not respond within 3 s
   When Priya asks for a document
   Then the bot apologises, says the archive is unreachable, and offers to retry

**NFRs:** p95 < 3 s for the tool call; read-only; document ID logged, user PII not logged
**Story points:** 5

**Speaker notes**
Notice criterion 2 – "does not guess". That's the whole reason this epic exists. Criterion 5 is the one teams always forget.

### Slide 5.5 – Story Splitting Patterns
**On slide**
| Pattern | LoDA example |
|---|---|
| By workflow step | Search → show result → request access |
| By data / type | Invoice, contract, HR record |
| By business rule | Found / not found / ambiguous |
| By interface | Teams first, portal later |
| Happy path first | Find by ID before fuzzy search |
| Spike | "Investigate LoDA search API latency" |

**Speaker notes**
If a story is 13 points or more, split it. Splitting by workflow step or by rule is usually the easiest.

### Slide 5.6 – E2 Story Breakdown
**On slide**
| ID | Story | Points |
|---|---|---|
| S2.1 | Find a document by ID | 5 |
| S2.2 | Search documents by type and date range | 5 |
| S2.3 | Request access to a document | 8 |
| S2.4 | Check archival status of my uploads | 5 |
| S2.5 | Show retention period of a document | 3 |
| S2.6 | Agent loop selects the right tool and cites the source | 8 |
| **Total** | | **34** |

**Speaker notes**
34 points with a velocity of ~20 points per sprint ≈ 2 sprints – consistent with the "L" T-shirt estimate. That's how high-level and detailed estimates validate each other.

### Slide 5.7 – Definition of Ready & Definition of Done
**On slide**
| Definition of Ready (DoR) | Definition of Done (DoD) |
|---|---|
| User story format complete | Code merged via reviewed PR |
| Acceptance criteria in G/W/T | All acceptance criteria pass |
| NFRs identified | Unit & integration tests green |
| Estimated | No critical review findings open |
| Dependencies known | Security & quality gates pass |
| Small enough for a sprint | Docs/release notes updated |
| | PO accepted |

**Speaker notes**
DoR protects developers from vague stories. DoD protects users from half-done work.

---

## Section 6 – Dev Cycle: Plan → Code → Review

### Slide 6.1 – The Dev Cycle
**On slide**
```
Story (Ready) → Plan → Code → Review → Test → Done
                  ↑               │
                  └── rework ─────┘
```

**Speaker notes**
This loop runs for every story. In an AI-enabled flow, the agent helps at every step – but a human approves at every gate.

### Slide 6.2 – Plan
**On slide**
- Understand the story and acceptance criteria
- Explore the codebase – what exists, what changes
- Technical design: interfaces, data, errors
- Break into **phases / tasks**
- Identify risks and test strategy
- **Gate:** tech lead approves the plan before code

**Speaker notes**
A 15-minute plan saves hours of rework. With AI, the plan is also the contract you give the agent.

### Slide 6.3 – Code
**On slide**
- Implement phase by phase from the approved plan
- Small, focused commits on a **feature branch**
- Tests alongside the code (or first)
- Follow team coding guidelines
- **Gate:** developer steers and checks each phase

**Speaker notes**
Small diffs are reviewable diffs. If the agent produces 1,000 lines in one go, nobody can review it properly.

### Slide 6.4 – Review
**On slide**
- Peer review via **pull request**
- Check: correctness vs acceptance criteria, design, readability, tests, security, performance
- AI review helps find issues; **human approval is mandatory**
- Findings: fix now, or backlog with reason
- **Gate:** reviewer approves the PR

**Speaker notes**
AI-generated code must go through the same – or stricter – review as human code. Never bypass quality gates to make a build green.

### Slide 6.5 – Test
**On slide**
- Tests derived from **acceptance criteria**
- Unit → integration → end-to-end
- Edge cases & error paths
- Coverage is a hint, not proof
- **Gate:** QA confirms tests prove the acceptance criteria

**Speaker notes**
Watch out for AI "testing its own homework" – generating code and then tests that just confirm whatever the code does. Tests must come from the acceptance criteria, not from the implementation.

### Slide 6.6 – AI Skills Across the Cycle
**On slide**
| Step | Skill | Human gate |
|---|---|---|
| Idea → Vision | `idea-to-vision` | PO |
| Vision → Epic | `epic-creation` | PO |
| Epic → Stories | `story-mode` | Refinement |
| Story → Plan | `plan-mode` | Tech lead |
| Plan → Code | `code-generation` | Developer |
| Code → Review | `review-mode` | Reviewer |

**Speaker notes**
These are the skills we use in the labs. Each one asks questions and waits for approval – that's human-in-the-loop by design.

---

## Section 7 – Sprints & Milestones

### Slide 7.1 – The Sprint
**On slide**
- Fixed time-box, typically **2 weeks**
- Ceremonies:
  | Ceremony | Purpose |
  |---|---|
  | Sprint Planning | Pick stories, commit to sprint goal |
  | Daily Stand-up | Sync, surface blockers |
  | Backlog Refinement | Prepare upcoming stories (DoR) |
  | Sprint Review | Demo working software, get feedback |
  | Retrospective | Improve the process |

**Speaker notes**
The sprint review is where Priya sees the chatbot – every two weeks, not after seven months.

### Slide 7.2 – Velocity & Capacity
**On slide**
- **Velocity** = story points completed per sprint (average of last 3)
- **Capacity** = available people-days this sprint
- Plan sprint scope ≈ velocity × (capacity / normal capacity)
- Track with a **burn-up chart**: scope line vs completed line

**Speaker notes**
Velocity is a planning tool for the team, not a performance metric for managers. Never compare velocity across teams.

### Slide 7.3 – Milestones
**On slide**
| Milestone | Goal | Exit criteria |
|---|---|---|
| **MVP** | Prove value on test data | Priya finds a document by ID with a source; internal demo accepted |
| **Pilot** | Real Finance users, safely | Login, permissions, guardrails, PII redaction live; 0 unauthorised disclosures |
| **GA** | All departments, operable | Gateway, observability, rate limits; cost and quality monitored |

**Speaker notes**
A milestone is a business checkpoint with exit criteria – not a date on its own.

### Slide 7.4 – LoDA Chatbot Release Plan
**On slide**
| Sprint | Team A | Team B | Milestone |
|---|---|---|---|
| 1 | E1 Chat foundation | E2 Archive tools (S2.1, S2.6) | |
| 2 | E3 Knowledge lookup | E2 Archive tools (S2.2–S2.5) | |
| 3 | E3 Knowledge lookup | E5 MCP server | **MVP** |
| 4 | E6 Authentication | E5 MCP server / E4 Session store | |
| 5 | E7 Authorization | E4 Session store | |
| 6 | E7 Authorization | E8 Guardrails | |
| 7 | E9 PII redaction | E8 Guardrails | **Pilot** |
| 8 | E10 Model gateway | E11 Observability | |
| 9 | E12 Edge layer | E11 Observability | |
| 10 | Hardening | Hardening | **GA** |

**Speaker notes**
Illustrative plan with two teams and 2-week sprints. The plan gets re-checked at every sprint review – that's the Agile part.

### Slide 7.5 – Traceability
**On slide**
```
Idea → Vision → Epic E2 → Story S2.1 → Plan → Commit/PR → Tests → Done
```
Every artifact links to the one before it.

**Speaker notes**
If an auditor asks "why does this code exist?", we can walk back to Priya's problem. That's the payoff of a disciplined SDLC.

---

# Part B – Hands-on Labs

> All outputs are written under `artifacts/`. Each lab's output is the next lab's input.
> Teams: 5 teams of 4. Each team works on the LoDA Chatbot.

## Lab 1 – Show & Tell: Idea → Epic Map (30 min)

### Slide L1.1 – Goal
**On slide**
- Watch the trainer turn the LoDA Chatbot idea into a vision and an epic map
- Skill: `idea-to-vision`
- Output: `artifacts/vision/product-vision.md`, epic map

**Speaker notes**
This one is a live demo. The trainer drives, the room answers the skill's questions.

### Slide L1.2 – Steps
**On slide**
1. Start the `idea-to-vision` skill with the one-line idea:
   > "A chatbot that lets department users ask the LoDA archive in plain language and get checked, permitted, traceable answers."
2. Choose source: **new product** (idea only)
3. Answer the guided questions together (users, problem, outcomes, scope)
4. Review the gap analysis – which lenses are missing?
5. Approve the vision
6. Derive the epic map from vision scope + risks (Slide 3.6)
7. T-shirt size each epic and draw the MVP / Pilot / GA lines

**Speaker notes**
Pause after the gap review and ask the room: what did the AI miss? Typical answers: authorization, PII, cost.

### Slide L1.3 – Human Gate
**On slide**
- **PO review:** Is the problem worth solving? Are outcomes measurable? Is the MVP line right?

**Speaker notes**
Make a conscious decision out loud – "approved" or "change X". That's the habit we want.

---

## Lab 2 – Epic Creation (45 min)

### Slide L2.1 – Goal
**On slide**
- Each team creates **E2 – Archive tools & agent loop** as a full epic
- Skill: `epic-creation`
- Input: `artifacts/vision/product-vision.md` + epic map
- Output: `artifacts/epics/E2-archive-tools.md`

### Slide L2.2 – Steps
**On slide**
1. Run `epic-creation` with the vision and the E2 line from the epic map
2. Answer the skill's questions (scope, users, constraints)
3. Check the result against the **epic anatomy** (Slide 4.3)
4. Add/correct: out of scope, NFRs, dependencies, risks
5. Confirm T-shirt size and milestone

**Speaker notes**
Compare with the reference epic on Slide 4.4 only after teams finish – otherwise they just copy it.

### Slide L2.3 – Checklist & Human Gate
**On slide**
- [ ] Outcome-oriented title
- [ ] Problem and outcome with metric
- [ ] Clear in / out of scope (authorization out → E7)
- [ ] Epic acceptance criteria
- [ ] NFRs: performance, security, privacy
- [ ] Dependencies and risks
- [ ] Size and milestone
- **PO review:** approve or send back

---

## Lab 3 – Story Creation (60 min)

### Slide L3.1 – Goal
**On slide**
- Break epic E2 into **INVEST** stories with **Given/When/Then** acceptance criteria
- Skill: `story-mode`
- Input: `artifacts/epics/E2-archive-tools.md`
- Output: `artifacts/stories/E2/*.md`

### Slide L3.2 – Steps
**On slide**
1. Run `story-mode` on the E2 epic
2. Generate the story list (compare with Slide 5.6)
3. For each story: check INVEST – mark any failing letter
4. Write full acceptance criteria for **S2.1 Find a document by ID** (happy path, not found, ambiguous, invalid, platform down)
5. Identify NFRs per story
6. **Planning Poker:** estimate each story in story points
7. Check: total points vs T-shirt size of the epic

**Speaker notes**
Planning Poker: everyone shows a card at the same time. If the highest and lowest differ a lot, they explain – that discussion is the real value.

### Slide L3.3 – Checklist & Human Gate
**On slide**
- [ ] Every story has As a / I want / So that
- [ ] Every story passes INVEST (or has a reason)
- [ ] S2.1 has ≥ 5 acceptance criteria incl. errors
- [ ] NFRs listed
- [ ] Story points estimated; sum consistent with epic size
- **Refinement review:** is S2.1 "Ready" (DoR)?

---

## Lab 4 – Dev Cycle: Plan → Code → Review (90 min)

### Slide L4.1 – Goal
**On slide**
- Take **S2.1 Find a document by ID** from Ready to Done
- Skills: `plan-mode` → `code-generation` → `review-mode`
- Outputs: `artifacts/plans/S2.1-plan.md`, code on feature branch, review findings

### Slide L4.2 – Step 1: Plan (25 min)
**On slide**
1. Run `plan-mode` with story S2.1
2. Answer clarifying questions one at a time
3. Expected plan shape:
   | Phase | Content |
   |---|---|
   | 1 | Tool contract: `search_document(document_id, document_type?)` → location, link, status |
   | 2 | Archive client: call LoDA platform search API, 3 s timeout, map errors |
   | 3 | Input validation: ID format, length |
   | 4 | Agent wiring: register tool, answer with source, never guess |
   | 5 | Tests from acceptance criteria 1–5 |
4. **Gate:** tech lead approves the plan

**Speaker notes**
The plan must reference the acceptance criteria by number. If a criterion has no test in phase 5, the plan is incomplete.

### Slide L4.3 – Step 2: Code (35 min)
**On slide**
1. Create a feature branch, e.g. `feature/S2.1-find-document-by-id`
2. Run `code-generation` on the approved plan
3. Review each phase before the agent moves on
4. Run the tests – all acceptance-criteria tests must pass
5. Commit in small steps

**Speaker notes**
Developers steer: if the agent drifts from the plan, stop it and correct it. Watch out for hardcoded URLs or credentials – they must come from configuration.

### Slide L4.4 – Step 3: Review (25 min)
**On slide**
1. Run `review-mode` on your commit(s)
2. For each issue card: **refactor**, **skip**, **elaborate**, or **backlog**
3. Swap PRs with another team for a human peer review
4. Review checklist:
   - [ ] Meets every acceptance criterion
   - [ ] Input validated at the boundary
   - [ ] Errors mapped to safe user messages (no stack traces)
   - [ ] No secrets in code or tests
   - [ ] No PII in logs
   - [ ] Tests derived from acceptance criteria, not from the code
   - [ ] Follows team code guidelines
5. **Gate:** human reviewer approves

**Speaker notes**
Ask teams to compare: what did the AI review find that the humans missed, and vice versa? Usually AI finds consistency issues; humans find "this isn't what the PO meant".

### Slide L4.5 – Definition of Done Check (5 min)
**On slide**
- [ ] PR reviewed and approved
- [ ] All acceptance criteria tests green
- [ ] No open critical findings
- [ ] Traceability: story S2.1 → plan → commits → tests
- [ ] PO accepts the demo: "Where is invoice 1234?" → location + link

---

# Wrap-up (15 min)

### Slide W.1 – What We Built
**On slide**
```
Idea → Vision → Epic Map (12 epics, 3 milestones) → Epic E2 → 6 stories → S2.1 Plan → Code → Reviewed PR
```

### Slide W.2 – Key Takeaways
**On slide**
- SDLC is the agreed path from idea to done – the phases never disappear
- Agile delivers value and learning early; Waterfall fits stable scope
- Inception focuses on **outcomes**; the epic map shows the whole product
- Epics give alignment; stories (INVEST + G/W/T) give testable value
- Plan → Code → Review runs for every story – with a **human gate** at every step
- AI accelerates each step; **accountability stays with people**

### Slide W.3 – Retro
**On slide**
- What worked well?
- Where did AI help most?
- Where did AI get it wrong – and who caught it?
- What will you use in your team next sprint?

**Speaker notes**
Collect answers on a board. The "where did AI get it wrong" column is the most valuable for the next training.

---

# Appendix

## A.1 Glossary
| Term | Meaning |
|---|---|
| SDLC | Software Development Life Cycle |
| Inception | Short kick-off to align vision, outcomes and scope |
| Outcome | Measurable change in user/business behaviour |
| Epic | Large body of work delivering a business outcome |
| Epic map | Visual layout of all epics by capability and release |
| Story | Smallest unit of user value deliverable in a sprint |
| INVEST | Independent, Negotiable, Valuable, Estimable, Small, Testable |
| G/W/T | Given / When / Then acceptance criteria format |
| NFR | Non-functional requirement (performance, security, …) |
| DoR / DoD | Definition of Ready / Definition of Done |
| T-shirt sizing | Relative epic-level estimate (XS–XL) |
| Story points | Relative story-level estimate (Fibonacci) |
| Velocity | Story points completed per sprint |
| MVP | Minimum Viable Product |
| Milestone | Business checkpoint with exit criteria |
| MCP | Model Context Protocol – standard way to expose tools to AI agents |

## A.2 Trainer Prep Checklist
- [ ] Fill real hour figures on Slide 0.3
- [ ] Confirm outcome targets on Slide 3.3 with the PO
- [ ] Lab repo prepared with a stub LoDA platform client for Lab 4
- [ ] `context/business-context.md` and `context/technical-context.md` filled for the LoDA Chatbot
- [ ] All skills tested end to end once before the session
- [ ] `artifacts/` folder empty at session start
