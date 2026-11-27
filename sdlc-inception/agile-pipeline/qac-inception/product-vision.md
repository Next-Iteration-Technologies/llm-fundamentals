# QAC – Product Vision

> Status: Draft | Version 0.2 | 2026-11-16. Redone after the 12 Nov roadmap meeting; v0.1 is in `v0.1/`. Time horizon: 1–2 years *(to be validated)*. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`; **MoM 12 Nov** = `../qac-sources/qac-roadmap-2026-11-12.md`.

## 1. Vision Statement

Every piece of work tells its owner what must happen, and tells the manager whether it did, so the formal yearly audit starts from evidence that is already on record.

*(Wording agreed with the user on 2026-11-16. Replaces the v0.1 statement "Keep LoDA ready for audit every day …". Builds on the PRD goal "QAC keeps LoDA ready for audit all year", PRD §2, and on the LoDA Manager's request for a proactive system, MoM 12 Nov 6:12, 10:47, 55:38.)*

## 2. Elevator Pitch

For the LoDA Manager, product owners and artifact owners who must show that processes and policies are followed, QAC is a compliance and process-adherence service that tells the owner what a piece of work requires when it starts, checks that it was done, and shows the manager the state of all open work. Unlike today's Excel sheets, emails, discussions and a once-a-year audit, it keeps the requirements and the evidence on record all year, so the formal audit (Part B) starts from checked evidence.

## 3. Product Vision Board

| Target group | Needs | Product | Business goals |
|--------------|-------|---------|----------------|
| P-04 The LoDA Manager; P-01 The Product Owner; P-02 The QC Auditor; P-03 The Control Designer | Be told what a piece of work requires when it starts (theme 1); see whether processes are followed (theme 2); find missing or empty proof while there is time to fix it (themes 4, 5); have global duties as checkable rules (themes 6, 8); see closure without a full re-audit (theme 7) | One registry of rules from policies and process definitions; guidance to the owner when work starts or moves; a check of the proof filed for each duty; a status view for owners and the manager; an evidence record the auditor can rely on | Lower audit effort; process steps and GDPR duties covered; a record that holds up in an external or BP audit |

## 4. Product Goals & Success Metrics

| ID | Goal (outcome) | Pain point theme | Metric | Baseline | Target |
|----|----------------|------------------|--------|----------|--------|
| G-01 | Audit evidence is collected and checked with far less manual work | 3 | Hours of manual collection + verification per audit cycle | 200 h or more (confirmed) | TBD |
| G-02 | Owners learn about missing, failing or empty proof while there is time to fix it | 4, 5 | Days from a proof becoming missing / failing / empty to the owner being told | Up to a year (found at the annual audit) | TBD |
| G-03 | Global policy duties are checked like any other duty | 6, 8 | Number of policies with reviewed rules in the registry and checked | 0 global policies in last year's audit | TBD (GDPR's 31 rules are the first acceptance set, PRD A1h) |
| G-04 | Every result and every closure can be re-checked by an auditor | 7 | Share of observations closed on a passing recheck with the proof on record | L3 not held; no recorded closure | TBD |
| G-05 | Owners know, when a piece of work starts, what the processes and policies require of it | 1 | Share of in-scope work items for which the owner was told the requirements at the start | None – owners rely on memory *(Bidurin; MoM 12 Nov 10:47)* | TBD |
| G-06 | The manager sees whether open work follows the process | 2 | Time for the manager to know what is done and what is missing for open work | Excel sheets, emails and discussions; not measured *(MoM 12 Nov 19:50)* | TBD |

Theme 9 (traceability to demand / BP) is not covered by a goal: it needs a process change outside QAC (PRD §11).

## 5. Scope

QAC has two parts. **Part A** is the proactive system, working continuously. **Part B** is the formal audit, run once a year. *(PRD §3; user input, 2026-11-16)*

### 5.1 In Scope

First scope for Part A: the steps of the DC (demand and consulting) process only. *(User input, 2026-11-16)*

| ID | Capability area (what users will be able to do) | Goals served | Part |
|----|------------------------------------------------|--------------|------|
| C-01 | Control designers turn a policy text into draft rules and review them before use | G-03 | A |
| C-02 | Control designers keep rules from all policies and process definitions in one registry: add, change, version, retire, with history | G-03, G-04 | A |
| C-03 | Product Owners see, for each rule, what proof is needed and where to file it, and file it there | G-01, G-02 | A |
| C-04 | Product Owners get a pass / needs review / fail result for each rule, with the proof quoted; proof that is empty is flagged; a person verifies what the system cannot judge | G-01, G-02 | A |
| C-05 | Product Owners receive observations, decide fix or ignore, and see a fix closed only after a passing recheck | G-02, G-04 | A |
| C-06 | Everyone sees status per rule, BP, product line, level and policy | G-02 | A |
| C-07 | QC auditors use the collected evidence and observation history in the annual audit | G-01, G-04 | B |
| C-08 | Owners are told, when a piece of work starts or moves in Jira, what the processes and policies require of it | G-05 | A |
| C-09 | Owners and the LoDA Manager see, for each piece of open work, what is done, what is missing and what comes next | G-06, G-02 | A |

### 5.2 Out of Scope

- Creating documents (Notes; BC §9).
- Deciding which regulations and articles apply to LoDA (PRD DEC-01).
- Reading source systems other than Jira and CSP (SNOW, C4MB, RoPAdigital); QAC does not read email (MoM 12 Nov 47:26).
- Reading images and screenshots automatically: a person checks them for now (MoM 12 Nov 48:16).
- Processes other than the DC process steps in the first scope; further processes follow one by one (MoM 12 Nov 40:50).
- Line-by-line content review, for example whether a user guide is accurate (BC §7; MoM 12 Nov 49:54).
- The final human sign-off of the audit; QAC supports it (PRD §4).
- Linking evidence to a demand or BP across Jira boards (process change, PRD §11).

## 6. Open Questions

1. The formal audit procedure (V-10) decides how much of C-07 QAC can do; until then C-07 is "use the evidence", not "run the audit". *(assumed – to be validated)*
2. Jira events are now the main trigger (C-08, C-09). PRD decision DEC-13 (CSP only; pivots later) is treated as overturned by the 12 Nov meeting. *(assumed – to be validated with the PRD owner)*
3. The build team estimates that watching all systems would be a very large effort, and that each process needs its own analysis (MoM 12 Nov 14:40, 26:37). The DC-only first scope addresses this; the size of later processes is not known. *(to be validated after the Monday planning call)*
4. How the owner is told when work starts: dashboard, email, Teams or Jira (Q-A4). Default: dashboard first. *(assumed – to be validated)*
5. Reminders before a proof is due (PRD FR-A11) need due dates; with events as triggers the dates come from the step and its SLA. *(assumed – to be validated)*
6. Architecture, model choice, OCR and hosting are not part of the vision; they are in the PRD and architecture documents.
