# QAC – Product Vision

> Status: Draft | Version 0.1 | 2026-11-13. Time horizon: 1–2 years *(to be validated)*. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`.

## 1. Vision Statement

Keep LoDA ready for audit every day: Product Owners see a missing or failing proof while there is time to fix it, and auditors start from evidence that is already collected and checked.

*(Chosen by Claude from three drafts; see `run-notes.md` §1. Builds on the PRD goal "QAC keeps LoDA ready for audit all year", PRD §2.)*

## 2. Elevator Pitch

For Product Owners and QC auditors at LoDA who must prove compliance with many policies, QAC is a compliance-evidence service that checks the proof for every rule each day and tells the owner what is missing or failing. Unlike today's once-a-year audit with spreadsheets checked by hand, it keeps the evidence and the reason for each result on record all year.

## 3. Product Vision Board

| Target group | Needs | Product | Business goals |
|--------------|-------|---------|----------------|
| P-01 The Product Owner; P-02 The QC Auditor; P-03 The Control Designer | Know what proof is missing, early (themes 1, 2); have global duties as checkable rules (theme 3); see closure without a full re-audit (theme 4); one versioned rule set (theme 5) | One registry of rules from all policies; a daily check of the proof filed for each rule; observations to owners; an evidence record auditors can rely on | Lower audit effort; GDPR and other global duties covered; a record that holds up in an external or BP audit |

## 4. Product Goals & Success Metrics

| ID | Goal (outcome) | Pain point theme | Metric | Baseline | Target |
|----|----------------|------------------|--------|----------|--------|
| G-01 | Audit evidence is collected and checked with far less manual work | 1 | Hours of manual collection + verification per audit cycle | 200 h or more (confirmed) | TBD |
| G-02 | Owners learn about missing or failing proof while there is time to fix it | 2 | Days from a proof becoming missing / failing to the owner being told | Up to a year (found at the annual audit) | TBD |
| G-03 | Global policy duties are checked like any other duty | 3, 5 | Number of policies with reviewed rules in the registry and checked | 0 global policies in last year's audit | TBD (GDPR's 31 rules are the first acceptance set, PRD A1h) |
| G-04 | Every result and every closure can be re-checked by an auditor | 4 | Share of observations closed on a passing recheck with the proof on record | L3 not held; no recorded closure | TBD |

Theme 6 (traceability to demand / BP) is not covered by a goal: it needs a process change outside QAC (PRD §11) and the deferred pivot phase (DEC-13).

## 5. Scope

### 5.1 In Scope

| ID | Capability area (what users will be able to do) | Goals served |
|----|------------------------------------------------|--------------|
| C-01 | Control designers turn a policy text into draft rules and review them before use | G-03 |
| C-02 | Control designers keep rules from all policies in one registry: add, change, version, retire, with history | G-03, G-04 |
| C-03 | Product Owners see, for each rule, what proof is needed and where to file it, and file it there | G-01, G-02 |
| C-04 | Product Owners get a pass / needs review / fail result for each rule, every day or on request, with the proof quoted | G-01, G-02 |
| C-05 | Product Owners receive observations, decide fix or ignore, and see a fix closed only after a passing recheck | G-02, G-04 |
| C-06 | Everyone sees status per rule, BP, product line, level and policy | G-02 |
| C-07 | QC auditors use the collected evidence and observation history in the annual audit | G-01, G-04 |

### 5.2 Out of Scope

- Creating documents (Notes; BC §9).
- Deciding which regulations and articles apply to LoDA (PRD DEC-01).
- Reading source systems directly (SNOW, C4MB, RoPAdigital, email) and step / event "pivots" – later phase (PRD DEC-13).
- Line-by-line content review (BC §7).
- The final human sign-off of the audit; QAC supports it (PRD §4).
- Linking evidence to a demand or BP across Jira boards (process change, PRD §11).

## 6. Open Questions

1. The formal audit procedure (V-10) decides how much of C-07 QAC can do; until then C-07 is "use the evidence", not "run the audit". *(assumed – to be validated)*
2. Reminders before a proof is due (PRD FR-A11) need due dates; without pivots they come from rule dates only. Kept inside C-06 for later releases. *(assumed – to be validated)*
3. Architecture, model choice, OCR and hosting are not part of the vision; they are in the PRD and architecture documents.
