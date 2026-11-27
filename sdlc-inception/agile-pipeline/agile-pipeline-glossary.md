# Agile Product Pipeline – Glossary

Companion to `agile-product-pipeline.md`. It covers every practice and artifact named there, with:

- **What it is:** the definition.
- **DC example:** an example from the LoDA Demand Handling & Consulting (DC) run in `dc-inception/`.
- **Comes from:** the original source.

Where a term has no single author, the "Comes from" column says so.

## 1. Foundations

| Term | What it is | DC example | Comes from |
|------|-----------|------------|-----------|
| **Agile** | A way of building products in short cycles. Working software comes early and often, and the plan changes as the team learns. It is a set of values and principles, not a method. | Instead of building all 12 epics first, ship a thin MVP, run one pilot demand through it, then adjust. | *Manifesto for Agile Software Development*, 17 authors (Beck, Cockburn, Fowler, Schwaber, Sutherland and others), Snowbird, Utah, 2001. |
| **Stage gate** | A checkpoint between stages. Work goes on only when agreed criteria are met. | The Discovery gate: the Demand Owner and Demand Manager confirm that "demands wait unseen on the Business Partner" is worth solving. | Robert G. Cooper, *Stage-Gate* model (1980s; *Winning at New Products*, 1986). |
| **Feedback loop** | Learning from delivery flows back into discovery and planning. | The pilot shows reminders go out too often, so the reminder timing story is reworked. | Build–Measure–Learn loop, Eric Ries, *The Lean Startup* (2011); inspect & adapt, Scrum. |
| **Traceability** | Every artifact carries the IDs of what it came from, so any story can be traced back to a pain point. | US-01 → E-MVP-01 → S-03 → T-02 → A-03 → PP-01-01. | Requirements engineering; Gotel & Finkelstein, "An Analysis of the Requirements Traceability Problem" (1994). |
| **Spine** | The core chain of this pipeline: Personas → As-Is Journey → To-Be Journey → Story Map → Epics → Stories. | The `dc-inception/` folder follows the spine file by file. | Our own label in this pipeline. It combines Design Thinking, journey mapping and User Story Mapping. |

## 2. Stage Practices

| Term | What it is | DC example | Comes from |
|------|-----------|------------|-----------|
| **Design Thinking** | A people-first way to solve problems in five modes: **Empathise → Define → Ideate → Prototype → Test**. You understand the people before you choose a solution. | Before any epic, the 12-11-2026 meeting transcript was used to understand what the Demand Owner actually struggles with: chasing Business Partners by email. | Roots in Herbert Simon, *The Sciences of the Artificial* (1969). Popularised by IDEO and the Stanford d.school (Hasso Plattner Institute of Design, 2005). Tim Brown, "Design Thinking", *Harvard Business Review* (2008). |
| **Lean UX** | Design work framed as **hypotheses to test** rather than requirements to deliver. Small experiments and shared team understanding replace heavy specification documents. | "We believe automatic reminders will cut Business Partner waiting time. We will know when waiting time per demand drops on the pilot demand." | Jeff Gothelf with Josh Seiden, *Lean UX* (O'Reilly, 2013). It builds on Lean Startup and Design Thinking. |
| **Agile Inception Deck** | Ten questions a team answers in a short kick-off (days, not months) to align on why, what and how. Examples are "Why are we here?", the elevator pitch, the product box, the NOT list and "What's going to give?". | The DC product vision, the in/out-of-scope list and the hosting decision (on-prem) answer deck questions. | Jonathan Rasmusson, *The Agile Samurai* (Pragmatic Bookshelf, 2010). |
| **Disciplined Agile (DA)** | A toolkit that adds the phases Scrum leaves out. It names an explicit **Inception** phase before **Construction** and **Transition**. | Our "Inception" stage (vision, to-be journey, blueprint) is DA's Inception phase. | Scott Ambler & Mark Lines, *Disciplined Agile Delivery* (2012). Owned by PMI since 2019. |
| **User Story Mapping** | Laying stories out as a two-dimensional map. The user's journey runs left to right (the **backbone**) and priority runs top to bottom. Horizontal lines cut releases. | `story-map.md`: T-01 to T-24 across, 53 cards (S-01 to S-53) below, and the MVP line drawn under 27 of them. | Jeff Patton, "It's All in How You Slice It" (*Better Software*, 2005); *User Story Mapping* (O'Reilly, 2014). |
| **Scrum** | A framework for delivery in fixed-length **sprints** (1–4 weeks). It has 3 accountabilities (Product Owner, Scrum Master, Developers), 5 events and 3 artifacts. | MVP stories such as US-01 are pulled into a sprint once they meet the Definition of Ready. | Ken Schwaber & Jeff Sutherland (OOPSLA, 1995), based on Takeuchi & Nonaka, "The New New Product Development Game", *HBR* (1986). Current rules: *The Scrum Guide* (2020). |

## 3. Stage 0 – Idea

| Term | What it is | DC example | Comes from |
|------|-----------|------------|-----------|
| **Lean Canvas** | A one-page business model. It covers problem, customer segments, unique value proposition, solution, channels, revenue, costs, key metrics and unfair advantage. | Problem: about 60 demands a year, each 30–40 h of effort and 1–2 months elapsed. Key metric: time waiting on the Business Partner. | Ash Maurya, *Running Lean* (2010), adapted from Alexander Osterwalder's Business Model Canvas (*Business Model Generation*, 2010). |
| **Opportunity Canvas** | A one-page canvas for a **feature or product inside an existing business**. It asks which problem, which users, what they do today, what changes for them, and how we measure it. | "Demand Owners lose days chasing replies. Today it's Outlook and memory. Tomorrow it's released reminders and a waiting overview." | Jeff Patton, derived from the Lean Canvas (described in *User Story Mapping*, 2014). |

## 4. Stage 1 – Discovery

| Term | What it is | DC example | Comes from |
|------|-----------|------------|-----------|
| **Stakeholder Map** | Everyone who affects or is affected by the product, usually placed on a **power/interest grid**. | `stakeholder-map.md`: SH-01 to SH-07, e.g. Business Partner (high interest, low power over the tool) and Demand Manager (high both). | Power/interest matrix, Aubrey Mendelow (1991). Stakeholder theory, R. Edward Freeman (1984). |
| **Research Findings** | What was learned from interviews, observation and documents, with the source of each finding. | `dc-context.md`: facts from the transcript with timestamps, e.g. "shared mailbox is the only intake". | Contextual inquiry, Hugh Beyer & Karen Holtzblatt, *Contextual Design* (1998). General UX research practice. |
| **Persona** | A short profile of a typical user built from research. It covers goals, tasks, frustrations and context, so the team designs for someone specific. | P-01 Demand Owner: runs the demand end to end and spends most time chasing replies. | Alan Cooper, *The Inmates Are Running the Asylum* (1999). |
| **Empathy Map** | A quadrant sketch of what a user **says, thinks, does and feels**. It is used to build or check a persona. | Demand Owner. Says: "I'll remind them again." Feels: uneasy that a demand might be forgotten. | Dave Gray (XPLANE). Published in Gray, Brown & Macanufo, *Gamestorming* (2010). |
| **As-Is Journey Map** | Today's process seen from the user's side: steps, touchpoints, emotions and pain points, in order. | `as-is-journey.md`: A-01 to A-21 across 7 stages, from "email arrives" to "SA/PO signed". | Service design and customer-experience practice (1990s–2000s). No single author. Widely documented by the Nielsen Norman Group. |
| **Pain Point** | A specific problem, delay or frustration a persona hits at a step. | PP-01-01: the Demand Owner updates the JIRA ticket by hand at almost every step (13 JIRA-tagged steps) before the flow can continue. | General UX term. No single author. |
| **Problem Statement** | One clear sentence of the problem worth solving, who has it and why it matters. It contains no solution. | "Demands stall because waits on the Business Partner go unnoticed, so decisions take 1–2 months." | Design Thinking "Define" mode (Stanford d.school). |
| **How Might We (HMW)** | A problem reframed as an open question that invites ideas. | "How might we make sure no demand waits on the Business Partner without anyone knowing?" | Min Basadur at Procter & Gamble (1970s). Popularised by IDEO. |

## 5. Stage 2 – Inception

| Term | What it is | DC example | Comes from |
|------|-----------|------------|-----------|
| **Product Vision** | The destination in a few sentences: for whom, what problem, what the product is, and why it is different. | "LoDA Demand Assistant": faster to a decision, because nothing waits unseen. | Inception Deck (Rasmusson, 2010). Roman Pichler's Product Vision Board (2011). |
| **Elevator Pitch** | A fixed template: *For* [user] *who* [need], *the* [product] *is a* [category] *that* [benefit]. *Unlike* [alternative], *our product* [difference]. | "For Demand Owners who lose days chasing replies, the LoDA Demand Assistant is a demand tracker that prepares every follow-up. Unlike Outlook folders, it shows every wait." | Geoffrey Moore, *Crossing the Chasm* (1991). |
| **Product Box** | Designing the imaginary retail box for the product: its name, three key benefits and a slogan. It forces focus on what users value. | Front: "Nothing waits unseen." Back: registered in JIRA · reminders ready to release · waiting overview. | Luke Hohmann, *Innovation Games* (2006). Used in Rasmusson's Inception Deck. |
| **Product Goals & Success Metrics** | Measurable outcomes the product must achieve, each with a baseline and a target. | G-01: cut waiting time on the Business Partner. G-03: every waiting demand is visible. | General product management practice. Goals are often written as OKRs. |
| **OKRs (Objectives & Key Results)** | An **Objective** says what we want. Two to four **Key Results** say how we know we got there. | Objective: decisions come faster. KR: no demand waits over X days without a reminder. | Andy Grove at Intel (1970s). John Doerr, *Measure What Matters* (2018). |
| **In / Out of Scope ("NOT list")** | An explicit list of what the product will and will not do. Out of scope matters as much as in scope. | In: shared mailbox, JIRA Cloud. Out of MVP: login/SSO, Teams connector, AI drafting. | Inception Deck, "The NOT list" (Rasmusson, 2010). |
| **To-Be Journey Map** | The future process after the product exists. It is the same journey as the as-is map, redesigned. | `to-be-journey.md`: T-01 to T-24, each with an automation level (A, B, C or A+B). | Service design practice. It pairs with the As-Is Journey Map. |
| **Service Blueprint** | The journey plus everything **behind** it: the **frontstage** (what users see), the **backstage** (staff actions), **support processes** (systems) and handoffs. | `service-blueprint.md`: when the Demand Owner releases a reminder, the backstage is a JIRA status check and a mail send from the shared mailbox. | G. Lynn Shostack, "Designing Services That Deliver", *HBR* (1984). |
| **Prototype / Wireframe** | A cheap, rough version of the product used to test an idea. A wireframe is a layout sketch with no styling. | A paper sketch of the "waiting on the Business Partner" overview, shown to the Demand Manager before building. | General design practice. Prototyping is a Design Thinking mode. |
| **Hypothesis & Experiment** | A testable belief: "We believe [change] will result in [outcome]. We'll know when [signal]." Each experiment checks one belief. | "We believe Demand Owners will release prepared reminders rather than write their own. We'll know when most reminders on the pilot are released unchanged." | Eric Ries, *The Lean Startup* (2011). Hypothesis statements: Gothelf & Seiden, *Lean UX* (2013). |
| **Architecture Vision** | A high-level picture of the technical solution: its main building blocks, integrations and key constraints. | On-prem hosting. Reads the shared mailbox and writes to JIRA Cloud. Files on SharePoint/OneDrive. | TOGAF Architecture Development Method, Phase A "Architecture Vision" (The Open Group). |
| **Non-Functional Requirements (NFRs)** | Quality needs rather than features, such as security, performance, availability and usability. | Demand data stays on-prem. No external AI provider sees demand content. | Quality model in ISO/IEC 25010 (2011, revised 2023). |
| **Enabler** | Technical or exploration work that has no direct user value but makes later value possible, e.g. infrastructure or architecture. | Mailbox and JIRA access. In DC these are listed as epic dependencies, not separate enabler epics. | SAFe, Scaled Agile Framework (Dean Leffingwell). |
| **Trade-off Sliders** | Scope, time, cost and quality are ranked so that only one can be "fixed". The team knows what gives first under pressure. | Time to the pilot is fixed. Scope gives first (AI drafting moves to a later release). | Inception Deck, "What's going to give?" (Rasmusson, 2010). |
| **Lean Business Case** | A short case covering the problem, expected value, rough size, cost and the go/no-go decision. It does not replace the backlog. | About 60 demands a year × hours saved per demand vs. the cost of an MVP team for N sprints. | SAFe Lean Portfolio Management (Scaled Agile, Inc.). |
| **RAID Log** | A running list of **R**isks, **A**ssumptions, **I**ssues and **D**ependencies, each with an owner. | Dependency: shared-mailbox access. Assumption: JIRA Cloud allows the needed integration. | General project management practice. No single author. |
| **Team Charter / Working Agreement** | How the team works together: purpose, roles, ceremonies, communication and decision rules. | "Demand Manager confirms to-be changes. Stories are reviewed in the live session before a sprint." | General team practice. No single author. |
| **Definition of Ready (DoR)** | A checklist a story must meet **before** it enters a sprint. | US-01 has acceptance criteria, its dependency (mailbox access) is cleared, and it is small enough for one sprint. | Common Scrum practice, popularised by Scrum Inc. It is **not** part of the Scrum Guide. |
| **Definition of Done (DoD)** | The quality bar every increment must meet to count as finished. | Tested on a real forwarded demand email, deployed on-prem, and the Demand Owner has accepted it. | *The Scrum Guide* (Schwaber & Sutherland). A formal commitment for the Increment since 2020. |

## 6. Stage 3 – Backlog Definition

| Term | What it is | DC example | Comes from |
|------|-----------|------------|-----------|
| **Backbone** | The top row of a story map: the user's activities or steps in order. | The to-be steps T-01 to T-24. | Jeff Patton, *User Story Mapping* (2014). |
| **Story Map Card** | One thing a user does at a backbone step, placed under that step. | S-08 "Release a prepared reminder", under T-05. | Jeff Patton (2014). |
| **Walking Skeleton** | The thinnest version that works end to end, touching every major part once. | The DC MVP: one demand goes from the mailbox to "Product Team notified", with most steps still manual. | Alistair Cockburn, *Crystal Clear* (2004). Used by Patton for the first release slice. |
| **MVP (Minimum Viable Product)** | The smallest release that delivers real value and lets you learn from real use. | MVP "Nothing waits unseen": 27 cards, 4 epics. | Term coined by Frank Robinson (2001). Popularised by Steve Blank and Eric Ries (*The Lean Startup*, 2011). |
| **Release Plan / Roadmap** | The order of releases, each with a goal, drawn as horizontal lines on the story map. | MVP → Release 2 "Less re-typing" → Release 3 "Clear ownership & consults" → Later "Evidence". | Jeff Patton (2014). Release planning from XP (Kent Beck, 1999). |
| **Epic** | A large body of work that delivers one **business outcome** and is too big for one sprint. It is broken down into stories. | E-MVP-02 "Questionnaire without chasing". | Mike Cohn, *User Stories Applied* (2004). Epic hypothesis statement: SAFe. |
| **Epic Hypothesis Statement** | An epic written as: For [users] who [need], the [solution] is a [what] that [value]. Unlike [current], our solution [difference]. Plus leading indicators and NFRs. | E-MVP-04 is measured by the leading indicator "how often the Demand Manager opens the overview between weekly calls". | SAFe (Scaled Agile, Inc.). |
| **User Story** | A small piece of user value written from the user's side: *As a* [role], *I want* [goal], *so that* [benefit]. | US-01: As a Demand Owner, I want each new demand email to become a JIRA demand, so that nothing sits unseen in the mailbox. | Kent Beck, Extreme Programming (*XP Explained*, 1999). Template: Connextra team (2001). |
| **3 Cs (Card, Conversation, Confirmation)** | A story is a short **card**, a **conversation** that adds the detail, and a **confirmation** in the form of acceptance tests. | The US-01 card is refined with the Demand Owner in the live session, then confirmed by Given/When/Then tests. | Ron Jeffries, "Essential XP: Card, Conversation, Confirmation" (2001). |
| **INVEST** | A good story is **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall and **T**estable. | US-02 "Replies do not create new demands" was split off US-01, so each is small and can be tested on its own. | Bill Wake, "INVEST in Good Stories, and SMART Tasks" (2003). |
| **Acceptance Criteria (Given / When / Then)** | Conditions a story must meet, in a scenario format. **Given** [context], **when** [action], **then** [result]. | Given a new email in the DC mailbox, when it is processed, then a JIRA demand exists with sender, subject and attachments. | Behaviour-Driven Development, Dan North (2006). Gherkin syntax from Cucumber (Aslak Hellesøy, 2008). |
| **Product Backlog** | The single ordered list of everything the product might need. It is owned by the Product Owner. | `stories/E-MVP-01-stories.md` is the start of the DC backlog. | *The Scrum Guide* (2020). |
| **Vertical Slice** | A piece of work that cuts through every layer (UI, logic, data, integration) so a user can see it working. | E-MVP-01 goes from mailbox through JIRA to an owner. It is not "build all connectors". | XP practice. The layer-cake metaphor appears in Bill Wake's story-splitting writing. Patton's release slices. |
| **Horizontal (layer) split** | Splitting by technical layer (database, API, UI). It is what this pipeline avoids, because nothing is usable until every layer is done. | Yesterday's map: MVP = E1 Connectors + E2 Model router, so no usable flow until GA. See `epic-cut-comparison.html`. | Named as an anti-pattern by Cohn, Wake and Patton. |
| **SPIDR** | Five ways to split a story: **S**pike, **P**ath, **I**nterface, **D**ata, **R**ules. | E-MVP-01: SP-01 (Spike), US-01 basic path (Path), US-02 "replies do not create new demands" (Rules), US-03 forwarded demands (Path variation). | Mike Cohn, Mountain Goat Software (2017). |
| **Spike** | A time-boxed piece of research to reduce uncertainty. It produces knowledge, not a feature. | SP-01: "How do we recognise a new demand in the mailbox?" | Kent Beck, Extreme Programming (1999). |

## 7. Stage 4 – Delivery (Scrum)

| Term | What it is | DC example | Comes from |
|------|-----------|------------|-----------|
| **Sprint** | A fixed time-box (1–4 weeks) in which a usable Increment is built. | Sprint 1: SP-01 and US-01. | *The Scrum Guide* (2020). |
| **Backlog Refinement** | Ongoing work to clarify, split and size upcoming stories so they meet the DoR. | Splitting E-MVP-02 into questionnaire, reminder and alert stories. | *The Scrum Guide* (2020). It is an activity, not a formal event. |
| **Sprint Planning** | The event that picks *why* (the Sprint Goal), *what* (stories) and *how* (a plan) for the sprint. | The team commits to US-01 and US-02 for Sprint 1. | *The Scrum Guide* (2020). |
| **Sprint Goal** | The single objective of the sprint. | "A new demand email shows up in JIRA, owned." | *The Scrum Guide* (2020). |
| **Sprint Backlog** | The Sprint Goal plus the selected stories plus the plan to deliver them. | US-01 and US-02 with their tasks. | *The Scrum Guide* (2020). |
| **Increment** | A usable step toward the product goal that meets the Definition of Done. | The intake flow is running on-prem against the real DC mailbox. | *The Scrum Guide* (2020). |
| **Sprint Review** | The team shows the Increment to stakeholders and adapts the backlog together. | Demo to the Demand Manager, who asks for an "unassigned" filter, so a new card is added. | *The Scrum Guide* (2020). |
| **Sprint Retrospective** | The team inspects how it worked and picks improvements. | "Get JIRA test data earlier." | *The Scrum Guide* (2020). Norm Kerth, *Project Retrospectives* (2001). |

## 8. Kept Up to Date Throughout

| Term | What it is | DC example | Comes from |
|------|-----------|------------|-----------|
| **Decision Log** | A dated record of each decision: the context, the options, the choice and who decided. | 2026-11-12: shared mailbox is the only intake. 2026-11-12: no login in the MVP. | Architecture Decision Records, Michael Nygard, "Documenting Architecture Decisions" (2011). |
| **Success Metrics Tracking** | Measuring the goals after each release against their baseline. | Waiting time on the Business Partner per demand, before vs. after the pilot. | General product practice. Lean Startup "innovation accounting" (Ries, 2011). |
| **Roadmap** | The release plan kept current as learning comes in. | Release 2 moves earlier if the pilot shows re-typing is the biggest cost. | General product management practice. |
