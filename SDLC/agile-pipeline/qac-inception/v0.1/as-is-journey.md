# QAC – As-Is Journey

> Status: Draft | Version 0.1 | 2026-11-13. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`.

## 1. Scenario

- **Start trigger:** A policy or regulation applies to LoDA (new, or amended).
- **End point:** The annual audit has a conclusion and every gap it found is closed. **Early exit today:** the final closure check (L3) is not held, so the journey ends after L2 with gaps of unknown status.
- **Personas mapped:** P-03 The Control Designer, P-01 The Product Owner, P-02 The QC Auditor – one shared journey, because each persona owns a different part of the same chain.
- **Sources:** Amina, Bidurin, Notes, MoM 14 Oct, MoM 15 Oct, MoM 2 Nov, BC, PRD.
- **Not mapped:** document creation (out of scope, Notes) and the formal external audit (procedure unknown, V-10).

## 2. Journey

### 2.1 Stages

| Stage | Steps | Persona | Goal of the persona in this stage |
|-------|-------|---------|-----------------------------------|
| 1 Duties defined | A-01 – A-02 | P-03 | Know which duties apply and what proof each needs |
| 2 Year-round upkeep | A-03 – A-04 | P-01 | Keep artifacts current |
| 3 Audit preparation | A-05 – A-06 | P-01 | Show the auditor where every artifact is |
| 4 Verification | A-07 – A-08 | P-02 | Judge each item and record observations |
| 5 Fix | A-09 | P-01 | Close the gaps within the window |
| 6 Closure | A-10 – A-11 | P-02 | Confirm the gaps are closed |

### 2.2 Steps

| Step ID | Stage | What the persona does | Touchpoint / channel | Others involved | Tools | Time / effort | Feeling | Pain points | Opportunities |
|---------|-------|----------------------|----------------------|-----------------|-------|---------------|---------|-------------|---------------|
| A-01 | 1 | P-03 collects the policies that apply to LoDA | Intranet, policy owners, meetings | CDP / LCO, department lead | Policy PDFs, register | TBD | TBD | PP-03-03: source texts missing (RISE 2.0, A 17.4, A 22) | Track which texts are missing per policy |
| A-02 | 1 | P-03 turns duties into checklist items and register rows | Spreadsheets | POs (classification) | QAC Checklist v3, v6.0, Compliance Checklist, Register | TBD | TBD | PP-03-01: manual conversion; PP-03-02: four checklists, conflicting frequencies; PP-03-04: no version or history | Draft rules from the text; one registry with versions |
| A-03 | 2 | P-01 creates or updates artifacts as work happens | CSP and other stores | Product-line team | CSP, C4MB, LeanIX, SNOW, file shares | TBD | TBD | PP-01-05: proof spread over many stores | Agree one filing place per duty |
| A-04 | 2 | P-01 checks the product checklist weekly from memory; creates a Jira card when something is due | Checklist, Jira | – | Spreadsheet, Jira | Weekly | TBD | PP-01-01: no trigger or reminder; PP-01-04: global duties not on the checklist | Show what is due and missing, every day |
| A-05 | 3 | Audit is announced; P-01 receives the audit sheet | Email / meeting | P-02 | QAC Checklist v3 | Once a year | TBD | – | – |
| A-06 | 3 | P-01 fills the audit sheet: link per artifact (column J), existence, remarks | Spreadsheet | – | QAC Checklist v3, CSP | 2–3 h per product line, ≈ 10 h total (MoM 15 Oct) | TBD | PP-01-02: manual sheet; PP-01-05: links in many stores | Collect the links automatically |
| A-07 | 4 | P-02 checks each item (L1): exists, updated, template, reviewer, version history, required elements | Links in the sheet | P-01 for questions | Spreadsheet, CSP, SharePoint | L1 ≈ 14 h (Amina) | TBD | PP-02-01: item-by-item by hand; PP-02-03: global duties outside scope; PP-02-04: no trace to demand / BP; PP-01-03: gaps only found now | Pre-checked evidence with the proof attached |
| A-08 | 4 | P-02 records an observation and remark per item | Spreadsheet | – | Audit-findings sheet | Part of L1 | TBD | PP-02-05: no defined record format | A structured record per observation |
| A-09 | 5 | P-01 fixes gaps within the fix window | CSP, documents | Product-line team | CSP | TBD | TBD | PP-01-03: some documents untouched for ≈ 2 years | Fix earlier, during the year |
| A-10 | 6 | P-02 re-reviews progress (L2) | Spreadsheet, links | P-01 | Spreadsheet | L2 ≈ 10 h (Amina) | TBD | PP-02-02: another full pass | Recheck only what changed |
| A-11 | 6 | P-02 does the final closure check (L3) – **not held last year** | – | P-01 | – | – | TBD | PP-02-02: closure not verified; PP-02-05: no record of closure | Close an observation only on a passing recheck |

### 2.3 Decision Points & Waiting Times

| Step ID | Decision or wait | Who decides / who is waited on | Possible outcomes | Typical duration |
|---------|-------------------|--------------------------------|-------------------|------------------|
| A-02 | Does this duty apply to LoDA, and how often must it be proved? | P-03 | Applies / not applicable / frequency unclear (conflict) | TBD |
| A-04 | Is anything due this week? | P-01, from memory | Create a Jira card / nothing | Weekly |
| A-07 | Is the item compliant? | P-02 | OK / observation | Per item |
| A-09 | Wait: fix window | P-01 is waited on | Fixed / not fixed | TBD (2024 timeline 21 Oct – 20 Nov, context only) |
| A-11 | Are the gaps closed? | P-02 | Closed / still open – **not decided last year** | – |

## 3. Handoffs Between Personas

| From (persona, step) | To (persona, step) | What is handed over | Known issues |
|----------------------|--------------------|---------------------|--------------|
| P-03, A-02 | P-01, A-04 | Checklist items per product | Four checklists disagree on frequency; global duties missing |
| P-01, A-06 | P-02, A-07 | Filled audit sheet with links | Manual; links point to many stores |
| P-02, A-08 | P-01, A-09 | Observations to fix | In a spreadsheet; no owner or target date per item *(to be validated)* |
| P-01, A-09 | P-02, A-10 | Fixed artifacts | Closure only seen in a full re-review |

## 4. Open Questions

1. Variant: demand-level artifacts (BRD per demand) follow the DC flow, and the link to the demand is lost after handover (PP-02-04). Mapped as a pain point, not as a separate journey. *(assumed – to be validated)*
2. Variant: event-driven duties (breach, BP offboarding) have no process step today (BC §6.2, §6.3). Not mapped; they belong to the deferred pivot phase. *(assumed – to be validated)*
3. Does the PO receive observations with an owner and target date today? The template Legend asks for both; whether last year's sheet had them is not known. *(assumed – to be validated)*
