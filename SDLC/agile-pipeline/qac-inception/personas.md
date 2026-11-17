# QAC – Personas

> Status: Draft | Version 0.2 | 2026-11-16. Redone after the 12 Nov roadmap meeting; v0.1 is in `v0.1/`. Basis: Research-based (meeting notes, auditor email, PRD, 12 Nov roadmap transcript), no direct user interviews. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`; **MoM 12 Nov** = `../qac-sources/qac-roadmap-2026-11-12.md`.

## 1. Persona Overview

| ID | Persona (role name) | Type | Stakeholder group | One-line summary |
|----|---------------------|------|-------------------|------------------|
| P-01 | The Product Owner | Primary | SH-01 | Owns a product line's or process team's artifacts and must keep their proof current; finds out about gaps only at audit time |
| P-02 | The QC Auditor | Primary | SH-02 | Checks every artifact by hand each audit; cannot see whether gaps were closed |
| P-03 | The Control Designer | Primary | SH-03 | Turns policies into rules; today the rules live in several spreadsheets that disagree |
| P-04 | The LoDA Manager | Primary | SH-12 (and SH-04) | Accountable for processes and policies being followed; tracks it through Excel, email and meetings and cannot see the whole picture |

## 2. P-01 – The Product Owner

### 2.1 Role & Context

Owns one product line (CSP, Saperion or DIP) or one process team (for example demand and consulting, DC). The persona covers both the PO and the artifact owner roles: for DC, the demand manager is the PO and the demand owner is the artifact owner *(user input; to be validated)*. Most artifacts are product-level: created once, then updated as new versions. Proof sits in CSP and other stores. For QAC, this persona is the one who must produce and file proof, follow the defined process steps, and fix what is missing. Proof is the responsibility of the PO or stream lead; QAC checks whether it was done. *(Bidurin; BC §5.3; PRD §5; MoM 12 Nov 42:43, 43:42)*

### 2.2 Goals

- Pass the audit without last-minute work. *(to be validated)*
- Know which artifacts are due or out of date for the product. *(Bidurin – "no reminders")*
- Know whether the process steps and documents for their demands are complete, and which come next. *(to be validated; MoM 12 Nov 55:15–55:42, build-team and LoDA Manager view)*

### 2.3 Responsibilities & Tasks

- Creates and updates the product's artifacts (process documents, Build Book, UAM review …). *(BC §5.6)*
- Creates and keeps the proof for their duties; how they do it is their job. *(MoM 12 Nov 42:43)*
- Follows the defined process steps and produces the documents each step requires. *(MoM 12 Nov 1:01:31)*
- Checks the product checklist weekly from memory and creates a Jira card when something is due. *(Bidurin)*
- At audit time fills the audit sheet: link to each artifact in column J, existence, remarks across all QAC tabs. *(MoM 15 Oct)*
- Fixes gaps the auditor finds within the fix window. *(Amina)*

### 2.4 Decisions They Own

- Whether to fix or ignore an observation (planned; TBC). *(PRD DEC-08)*

### 2.5 Pain Points & Frustrations

| ID | Pain point | Frequency | Impact | Source |
|----|-----------|-----------|--------|--------|
| PP-01-01 | No trigger or reminder; checks the checklist from memory | Weekly | Due artifacts are missed | Bidurin; BC §2 |
| PP-01-02 | Fills the audit sheet by hand: links, existence, remarks | Every audit | 2–3 h per product line, ≈ 10 h in total | MoM 15 Oct |
| PP-01-03 | Learns about gaps only at audit time | Every audit | Some documents not reviewed or updated for about two years | MoM 15 Oct |
| PP-01-04 | Does not know which global policy duties (GDPR, DORA, RoPA) apply to the product and what proof they need | Continuous | Global duties not covered | MoM 15 Oct; Notes |
| PP-01-05 | Proof lives in many stores (CSP, C4MB, SNOW, LeanIX, mailbox, file shares) | Every audit | Hard to show where the proof is | PRD A1 |
| PP-01-06 | Is not told, when work starts or moves, what the process and policies require of it, and cannot see which steps and documents are done, missing or next | Continuous | Gaps in the process found late | MoM 12 Nov 10:47, 55:15–55:42 *(to be validated – stated by the LoDA Manager about his team members, not by a PO)* |

### 2.6 Needs from the Initiative

- See, for each rule, what proof is needed and where to file it. *(PRD RC-12, RC-13)*
- Be told when proof fails or is missing, with the reason. *(PRD FR-A5, FR-A6)*
- Not fill an audit sheet by hand. *(to be validated)*
- Be told, when a piece of work starts or moves, what the processes and policies require of it. *(MoM 12 Nov 10:47; to be validated)*
- See per demand or process which steps are green and which are red. *(MoM 12 Nov 55:42; to be validated)*

### 2.7 Behaviours, Tools & Channels

- Jira (cards for due work; the single tracking system), CSP (document store), spreadsheets (checklists). *(Bidurin; MoM 14 Oct; MoM 12 Nov 38:06)*

### 2.8 Quotes from Research

Not applicable – the meeting notes are AI summaries, not verbatim.

## 3. P-02 – The QC Auditor

### 3.1 Role & Context

Runs the internal QAC audit for all product lines in levels: L1 (find gaps), time to fix, L2 (check progress), L3 (final closure, not held last year). Not a full-time role. *(Amina; MoM 15 Oct)*

### 3.2 Goals

- Reach a defensible audit conclusion with less manual checking. *(MoM 15 Oct – efficiency map)*
- Confirm that every gap was closed. *(Amina – L3 planned)*

### 3.3 Responsibilities & Tasks

- For each artifact: check it is at the given link, recently updated, follows the template, has a reviewer and version history, contains the required elements at a high level. *(MoM 15 Oct)*
- Record an observation and remark per item. *(MoM 15 Oct)*
- Re-review progress after the fix window (L2). *(Amina)*

### 3.4 Decisions They Own

- Whether an item is compliant, and the audit conclusion. *(MoM 15 Oct)*
- Confirming or rejecting a QAC-drafted observation in the formal audit (planned). *(PRD DEC-06)*

### 3.5 Pain Points & Frustrations

| ID | Pain point | Frequency | Impact | Source |
|----|-----------|-----------|--------|--------|
| PP-02-01 | Verifies every item by hand | Every audit | L1 ≈ 14 h, L2 ≈ 10 h | Amina |
| PP-02-02 | Closure needs another full pass; the final check (L3) was never held | Every audit | Fixes are not verified | Amina |
| PP-02-03 | Global regulations (DORA, RoPA, GDPR) were outside the audit scope | Every audit | Compliance gaps unchecked | MoM 15 Oct |
| PP-02-04 | Evidence cannot be traced back to the demand or BP after handover | Every demand-level check | Cannot prove project-level duties | MoM 14 Oct; DEP-08 |
| PP-02-05 | No defined formal procedure or record format for the audit | Every audit | The record may not satisfy an external auditor *(to be validated, V-10, V-11)* | PRD B1 |

### 3.6 Needs from the Initiative

- Evidence already collected and checked, with the proof behind each result. *(PRD FR-A31)*
- A history showing each observation through to closure. *(PRD B3)*

### 3.7 Behaviours, Tools & Channels

- QAC Checklist v3 and audit-findings spreadsheets; links to CSP and SharePoint. *(BC Sources; Amina)*

### 3.8 Quotes from Research

- "Level 3 / Final Audit: Planned as the final review to verify the closure of the remaining items. However, the final audit has not yet been conducted." – `amina-meeting-notes.md`

## 4. P-03 – The Control Designer

### 4.1 Role & Context

Member of the LoDA team (or policy owner / audit SME) who collects the policies that apply to LoDA and converts them into rules and checklist items. Private internal policies (RISE, CDP, A22, A17, GoBD) are converted in-house. *(BC §3; PRD §3A)*

### 4.2 Goals

- Have every applicable policy duty expressed as a rule that can be checked. *(PRD §3A)*
- Add or change rules without code changes. *(MoM 2 Nov – "flexibility to add the rules")*

### 4.3 Responsibilities & Tasks

- Collect policies that apply to LoDA. *(Notes; MoM 2 Nov)*
- Classify artifacts into project, product and global. *(Notes)*
- Write and review rules; review rules before QAC uses them. *(PRD DEC-01, RC-4)*

### 4.4 Decisions They Own

- Which policy clauses become rules and what proof each needs. *(PRD DEC-01)*

### 4.5 Pain Points & Frustrations

| ID | Pain point | Frequency | Impact | Source |
|----|-----------|-----------|--------|--------|
| PP-03-01 | Turning a long policy text into checkable items is manual | Per policy and amendment | Global policies not yet covered | PRD §3A; BC §6.3 |
| PP-03-02 | Four overlapping checklists with conflicting frequencies | Continuous | Unclear which duty is official | BC §10 C3–C8 |
| PP-03-03 | Source texts for RISE 2.0, A 17.4 and A 22 are not available | Per policy | Rules rest on summaries and assumed thresholds | PRD Q-B20; V-09 |
| PP-03-04 | Rules sit in spreadsheets: no version, no history, no check of their format | Per change | Cannot show which rule version a result used *(to be validated)* | PRD RC-6, FR-A22 |

### 4.6 Needs from the Initiative

- One place for rules from all policies, with versions and history. *(PRD FR-A20–FR-A22)*
- Help to draft rules from a policy text, marking unknown values instead of guessing. *(PRD A1g)*

### 4.7 Behaviours, Tools & Channels

- Spreadsheets (Regulatory Register, Compliance Checklist), policy PDFs, intranet policy pages. *(BC Sources; MoM 14 Oct)*

### 4.8 Quotes from Research

Not applicable.

## 5. P-04 – The LoDA Manager

### 5.1 Role & Context

Manager of LoDA and the highest-level stakeholder for QAC. Two leads report to him; this persona covers them too *(to be validated)*. He is accountable for the defined processes (demand and consulting, CSP, Saperion, development, operations) being followed and for compliance with policies such as GDPR. He does not create proof himself: the product owners and stream leads do. For QAC he is the person who needs to see the overall state, and who decides what QAC reads and how far it goes. Fits "demand manager" in the DC transcript *(to be validated, see Open Questions)*. *(User input; MoM 12 Nov 17:16–19:50, 42:43)*

### 5.2 Goals

- Have each piece of work show its owner, as it starts, what the processes and policies require of it. *(MoM 12 Nov 6:12, 10:47)*
- See at any time what has started and what is missing, on demand or as a daily snapshot. *(MoM 12 Nov 19:50)*
- Have the processes followed, so the internal audit "should always be green". *(MoM 12 Nov 57:17)*
- Cut the time spent on maintaining and verifying. *(MoM 12 Nov 57:17, 58:31)*
- Have GDPR and the team's own processes covered equally, because an external audit covers the whole portfolio. *(MoM 12 Nov 1:03:01–1:03:40)*
- Get a baseline product the team can extend, not a partial one that cannot be used. *(MoM 12 Nov 29:18)*

### 5.3 Responsibilities & Tasks

- Makes the owners responsible for creating their own proof, and expects QAC only to check that it was done. *(MoM 12 Nov 42:43, 43:42)*
- Hands over the process documentation: each activity, its documents, owner and source. *(MoM 12 Nov 1:01:31)*
- Sets the sources QAC reads: Jira as the single tracking system, CSP as the document store, no mailbox. *(MoM 12 Nov 34:16, 38:06, 47:26)*
- For duties without a document (user list, least privilege), gets the list or the role matrix confirmed by the business owners. *(MoM 12 Nov 17:53–18:16)*
- Asks the build team for assumptions, dependencies and out-of-scope items, and decides on timeline changes. *(MoM 12 Nov 50:33, 51:57)*

### 5.4 Decisions They Own

- Which systems QAC reads and where documents are kept. *(MoM 12 Nov 34:16, 47:26)*
- Whether images and screenshots are checked by a person or by a tool. *(MoM 12 Nov 48:16; stated as a preference)*
- Whether the project goes beyond the agreed timeline, taken with the leads. *(MoM 12 Nov 51:57, 52:01; to be validated)*

### 5.5 Pain Points & Frustrations

| ID | Pain point | Frequency | Impact | Source |
|----|-----------|-----------|--------|--------|
| PP-04-01 | Tracks processes and compliance through Excel sheets, emails and many discussions | Continuous | "Exhaustive"; cannot track it | MoM 12 Nov 19:50 |
| PP-04-02 | No single view showing whether the processes are followed, whichever system produced the data | Continuous | Cannot see what is started and what is missing | MoM 12 Nov 19:50, 22:12 |
| PP-04-03 | The internal audit is heavy and only once a year | Every audit | Time spent maintaining and verifying; 200 h or more (BC §8) | MoM 12 Nov 10:47, 57:17; BC §8 |
| PP-04-04 | A document can be uploaded as proof while it is empty | Per upload | Proof is counted that is not real | MoM 12 Nov 43:03 |
| PP-04-05 | Duties with no document behind them (user management, least privilege) have no check | Continuous | Compliance and process duties unproven | MoM 12 Nov 17:16–18:16 |
| PP-04-06 | An external audit covers the whole portfolio, not only GDPR, and there is no view across it | Per audit | Risk across about 145 applications *(his estimate)* | MoM 12 Nov 1:03:40, 59:04 |

### 5.6 Needs from the Initiative

- Each piece of work, as it starts, shows its owner what the processes and policies require of it. *(MoM 12 Nov 6:12, 10:47)*
- A dashboard showing, per demand or process, what is done, what is missing and what is next, with red and green. *(MoM 12 Nov 22:12, 55:15–55:42)*
- A check that finds whether proof exists, and whether it is real, not blank. *(MoM 12 Nov 43:03)*
- A human in the loop when the system cannot be sure, for example for images and screenshots. *(MoM 12 Nov 46:20, 48:16)*
- Duties covered across GDPR and the team's own processes. *(MoM 12 Nov 1:03:01)*

### 5.7 Behaviours, Tools & Channels

- Excel sheets, email and meetings today. *(MoM 12 Nov 19:50)*
- Jira for every activity going forward; CSP for documents. *(MoM 12 Nov 34:16, 38:06)*
- Comfortable with a Gantt chart to follow a scope of work. *(MoM 12 Nov 52:41)*

### 5.8 Quotes from Research

The transcript is machine-made, so the wording is rough.

- "we have to track it over the Excel sheets, we have to track it over the emails, we have to have a number of discussions" – MoM 12 Nov 19:50.
- "Internal auditing should always be green, right? Unless there are certain challenges." – MoM 12 Nov 57:17.

## 6. Open Questions

1. Is the QC auditor the same person in the formal annual audit (Part B), or is it an external auditor (V-11)? Default: P-02 covers the internal auditor in both parts. *(assumed – to be validated)*
2. Who files proof into CSP when the PO is not the producer (e.g. a DPA from Legal)? Default: the PO names the person (PRD RC-13, V-16). *(assumed – to be validated)*
3. Do the two leads under the LoDA Manager need their own persona? Default: no; P-04 covers them. *(assumed – to be validated)*
4. Should P-01 be split into a Product Owner and an Artifact Owner? Default: one persona with both roles, since v0.1 P-01 already covers both. *(assumed – to be validated)*
5. The DC transcript calls Balaji the demand manager; here the demand manager is the PO (P-01) and Balaji is P-04. *(assumed – to be validated)*
6. Is the Amina in the DC transcript (demand owner) the same person as the Amina in the QAC audit notes (QC auditor)? Not checked. *(to be validated)*
7. PP-01-06 and the PO need for a status view come from the LoDA Manager and the build team, not from a PO. A check with one PO is needed. *(to be validated)*
