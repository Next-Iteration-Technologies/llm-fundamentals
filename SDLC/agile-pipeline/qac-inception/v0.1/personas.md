# QAC – Personas

> Status: Draft | Version 0.1 | 2026-11-13. Basis: Research-based (meeting notes, auditor email, PRD), no direct user interviews. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`.

## 1. Persona Overview

| ID | Persona (role name) | Type | Stakeholder group | One-line summary |
|----|---------------------|------|-------------------|------------------|
| P-01 | The Product Owner | Primary | SH-01 | Owns a product line's artifacts and must keep their proof current; finds out about gaps only at audit time |
| P-02 | The QC Auditor | Primary | SH-02 | Checks every artifact by hand each audit; cannot see whether gaps were closed |
| P-03 | The Control Designer | Primary | SH-03 | Turns policies into rules; today the rules live in several spreadsheets that disagree |

## 2. P-01 – The Product Owner

### 2.1 Role & Context

Owns one product line (CSP, Saperion or DIP). Most artifacts are product-level: created once, then updated as new versions. Proof sits in CSP and other stores. For QAC, this persona is the one who must produce and file proof, and fix what is missing. *(Bidurin; BC §5.3; PRD §5)*

### 2.2 Goals

- Pass the audit without last-minute work. *(to be validated)*
- Know which artifacts are due or out of date for the product. *(Bidurin – "no reminders")*

### 2.3 Responsibilities & Tasks

- Creates and updates the product's artifacts (process documents, Build Book, UAM review …). *(BC §5.6)*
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

### 2.6 Needs from the Initiative

- See, for each rule, what proof is needed and where to file it. *(PRD RC-12, RC-13)*
- Be told when proof fails or is missing, with the reason. *(PRD FR-A5, FR-A6)*
- Not fill an audit sheet by hand. *(to be validated)*

### 2.7 Behaviours, Tools & Channels

- Jira (cards for due work), CSP (document store), spreadsheets (checklists). *(Bidurin; MoM 14 Oct)*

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

## 5. Open Questions

1. Is the QC auditor the same person in the formal annual audit (Part B), or is it an external auditor (V-11)? Default: P-02 covers the internal auditor in both parts. *(assumed – to be validated)*
2. Who files proof into CSP when the PO is not the producer (e.g. a DPA from Legal)? Default: the PO names the person (PRD RC-13, V-16). *(assumed – to be validated)*
