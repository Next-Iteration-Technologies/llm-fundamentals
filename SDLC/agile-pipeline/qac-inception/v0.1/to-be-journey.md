# QAC – To-Be Journey

> Status: Draft | Version 0.1 | 2026-11-13. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`.

## 1. Scenario & Design Principles

- **Scenario:** Same as the as-is journey – from a policy that applies to LoDA to an audit conclusion with every gap closed.
- **Personas:** P-03 The Control Designer, P-01 The Product Owner, P-02 The QC Auditor.
- **Design principles:**
  1. The proof is always filed in CSP; QAC reads CSP only – PRD DEC-13 *(working basis, V-19)*.
  2. QAC checks; people decide. The owner decides fix or ignore; the auditor decides the conclusion – PRD DEC-06, DEC-08.
  3. Every result shows its proof: quotes that appear word for word in the proof, the rule version, a snapshot – PRD FR-A30, FR-A31.
  4. No proof found means "needs review", not "fail" – PRD A1f.
  5. A rule never goes live unreviewed – PRD RC-4, DEC-01.
  6. Rules change without code changes – MoM 2 Nov; PRD FR-A4.

## 2. Journey

### 2.1 Steps

| Step ID | Stage | What the persona does | Touchpoint / channel | Change type | Replaces (A-IDs) | Resolves (PP-IDs) | Goals | Capability | Expected experience |
|---------|-------|----------------------|----------------------|-------------|------------------|-------------------|-------|------------|---------------------|
| T-01 | 1 Rules ready | P-03 obtains the policy text that applies | Intranet, policy owners | Unchanged | A-01 | – (PP-03-03 unresolved) | G-03 | C-01 | As today |
| T-02 | 1 Rules ready | P-03 runs the policy-to-rule skill on the text and gets draft rules, with unknown values marked "to confirm" | Policy-to-rule skill | New | A-02 | PP-03-01 | G-03 | C-01 | A first draft in minutes instead of a manual conversion *(to be validated)* |
| T-03 | 1 Rules ready | P-03 reviews and edits the draft rules | Rule file | Changed | A-02 | PP-03-01 | G-03 | C-01 | Reviews instead of writing from scratch |
| T-04 | 1 Rules ready | P-03 uploads the rules to the registry in the QAC dashboard; an upload that breaks the contract is rejected with reasons | QAC dashboard | New | A-02 | PP-03-02, PP-03-04 | G-03, G-04 | C-02 | One registry, each rule tagged with its policy and versioned |
| T-05 | 1 Rules ready | A LoDA-team reviewer approves the rules before QAC uses them | QAC dashboard | New | A-02 | PP-03-04 | G-04 | C-02 | It is on record who approved which rule version |
| T-06 | 2 Proof filed | P-01 sees, for each rule that applies, what proof is needed, where to file it in CSP and who captures it | QAC dashboard | New | A-04, A-05 | PP-01-04, PP-01-05 | G-02 | C-03 | No guessing which duties apply or where proof goes |
| T-07 | 2 Proof filed | P-01 (or the named person) files the proof – document, downloaded file or screenshot – in the rule's CSP place | CSP | Changed | A-03, A-06 | PP-01-02, PP-01-05 | G-01 | C-03 | Proof filed once, in one known place; no audit sheet |
| T-08 | 3 Daily check | QAC checks every applicable rule daily, or on request for one BP or rule set: finds the proof, checks it, gives pass / needs review / fail with quotes | – (backstage) | Automated | A-06, A-07 | PP-02-01, PP-02-03 | G-01, G-03 | C-04 | Results without anyone opening each link |
| T-09 | 3 Daily check | P-01 sees status per rule and BP, and per product line, level and policy | QAC dashboard | New | A-04 | PP-01-01, PP-01-03 | G-02 | C-06 | Knows each morning what is red *(to be validated)* |
| T-10 | 4 Fix | P-01 receives an observation for each fail or needs review: what is wrong, which rule, which proof | QAC dashboard (channel open, Q-A4) | Automated | A-08 | PP-01-03 | G-02 | C-05 | Told during the year, not at the audit |
| T-11 | 4 Fix | P-01 decides fix or ignore, with a reason | QAC dashboard | New | A-09 | PP-02-05 | G-04 | C-05 | The decision and its reason are on record |
| T-12 | 4 Fix | P-01 fixes and refiles the proof; QAC rechecks on the next run and closes the observation only when the check passes | CSP, QAC dashboard | Changed | A-09, A-10, A-11 | PP-02-02 | G-04 | C-05 | Closure is proven by a passing check, not by a re-review |
| T-13 | 5 Annual audit | P-02 opens the evidence for the audit period: results, proof snapshots, quotes, observations and decisions | QAC dashboard | Changed | A-05, A-07, A-08 | PP-02-01, PP-02-05 | G-01, G-04 | C-07 | Starts from checked evidence, not an empty sheet |
| T-14 | 5 Annual audit | P-02 confirms closure from the recheck history and records the audit conclusion | QAC dashboard | Changed | A-10, A-11 | PP-02-02 | G-04 | C-07 | The final closure check (today's L3) actually happens |

### 2.2 Removed As-Is Steps

| As-is step | Why it is no longer needed |
|------------|----------------------------|
| – | No as-is step is removed. A-06 (fill the audit sheet) and A-10 (full L2 re-review) shrink into T-07 and T-12. |

### 2.3 Decision Points

| Step ID | Decision | Owner | Possible outcomes |
|---------|----------|-------|-------------------|
| T-03 | Is each draft rule right and complete? | P-03 | Keep / edit / drop |
| T-05 | Can this rule set go live? | LoDA-team reviewer (P-03 role) | Approved / sent back |
| T-11 | Fix or ignore the observation? | P-01 | Fix / ignore (reason) |
| T-14 | Is the item compliant and the gap closed? | P-02 | Closed / still open / accepted risk *(allowed? Q-B9)* |

## 3. Handoffs Between Personas

| From (persona, step) | To (persona, step) | What is handed over | How it improves on today |
|----------------------|--------------------|---------------------|--------------------------|
| P-03, T-05 | P-01, T-06 | Approved rules with proof kind, CSP place and who captures | One rule set instead of four checklists |
| P-01, T-07 | QAC, T-08 | Proof filed in CSP | No audit sheet with links |
| QAC, T-10 | P-01, T-11 | Observation with rule and proof | Arrives during the year, not at audit time |
| P-01, T-12 | P-02, T-14 | Observation history up to a passing recheck | Closure visible without a full re-review |

## 4. Unresolved Pain Points

| Pain point | Reason not resolved |
|------------|---------------------|
| PP-03-03 Source texts missing (RISE 2.0, A 17.4, A 22) | Outside QAC; depends on CDP / LCO and GIS (PRD Q-B20) |
| PP-02-04 No trace from evidence to demand / BP | Needs a shared demand / BP ID (PRD DEP-08, §11) and the deferred pivot phase (DEC-13) |
| PP-01-01 (partly) Reminders *before* a proof is due | Needs due dates per rule; without pivots only date-based rules can remind (PRD FR-A11) |

## 5. Open Questions

1. How the owner receives an observation – dashboard, email, Teams, Jira (Q-A4)? Default: dashboard first. *(assumed – to be validated)*
2. Which BPs and steps a rule applies to on a given day, without Jira pivots (Q-A35)? Default: a BP list kept in QAC. *(assumed – to be validated)*
3. Does T-13/T-14 match the formal audit procedure (V-10)? Default: it supports the internal QC audit only until the procedure is known. *(assumed – to be validated)*
4. Who approves rules at T-05, and is that the same person as the author (Q-A32)? Default: a second LoDA-team member. *(assumed – to be validated)*
