# QAC – Service Blueprint

> Status: Draft | Version 0.1 | 2026-11-13. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`.

## 1. How to Read This Blueprint

- **Persona action** – what the persona does (from the to-be journey).
- **Frontstage** – what the persona sees or interacts with.
- ─ ─ ─ *line of visibility* ─ ─ ─
- **Backstage** – actions by people or the product that the persona does not see.
- **Support systems & data** – systems and information the step relies on, in business terms.
- **Evidence** – documents or records the step produces.

## 2. Stage: 1 Rules ready

| Step ID | Persona action | Frontstage | Backstage (who / what) | Support systems & data | Handoff to | Decision & owner | Evidence |
|---------|----------------|-----------|------------------------|------------------------|-----------|------------------|----------|
| T-01 | P-03 obtains the policy text | Policy document | Policy owner provides the text | Intranet, policy library | none | none | Policy text and its version |
| T-02 | P-03 runs the policy-to-rule skill | Draft rules, each field filled or "to confirm" | Product drafts rules on the on-prem model | Policy-to-rule skill; registry contract | none | none | Draft rule file |
| T-03 | P-03 reviews and edits | Rule file | – | Rule file | LoDA-team reviewer | Keep / edit / drop – P-03 | Reviewed rule file |
| T-04 | P-03 uploads | Upload screen: accepted, or rejected with the rule and field that fail | Product checks each rule against the contract and stores the set as a new version | Rule registry | LoDA-team reviewer | none | Registry version; upload log (who, when) |
| T-05 | Reviewer approves | Rule set waiting for approval | Product makes the approved version the live one | Rule registry | P-01 | Go live – LoDA-team reviewer | Approval record (who, when, version) |

## 3. Stage: 2 Proof filed

| Step ID | Persona action | Frontstage | Backstage (who / what) | Support systems & data | Handoff to | Decision & owner | Evidence |
|---------|----------------|-----------|------------------------|------------------------|-----------|------------------|----------|
| T-06 | P-01 looks up the rules that apply | List of rules per BP / product: proof needed, CSP place, who captures, when | Product selects rules by policy, level and condition | Rule registry; BP list *(to be validated, Q-A35)* | none | none | none |
| T-07 | P-01 files the proof | CSP folder for the rule | Person named in the rule captures documents, downloaded files or screenshots | Document store (CSP) | QAC | none | Proof file in CSP |

## 4. Stage: 3 Daily check

| Step ID | Persona action | Frontstage | Backstage (who / what) | Support systems & data | Handoff to | Decision & owner | Evidence |
|---------|----------------|-----------|------------------------|------------------------|-----------|------------------|----------|
| T-08 | (none – automated); P-01 may start a run for one BP or rule set | "Run now" and run progress | Product finds the proof, reads its text (screenshots need text recognition), checks dates and lists by fixed rules and judgement with the on-prem model, verifies every quote, sets the verdict | Document store (CSP); rule registry; on-prem model; evidence log | P-01 | none | Evidence-log entry per rule: proof snapshot, verdict, quotes, rule version, model, run type |
| T-09 | P-01 checks status | Status green / amber / red per rule, BP, product line, level and policy | Product rolls results up | Evidence log | none | none | none |

## 5. Stage: 4 Fix

| Step ID | Persona action | Frontstage | Backstage (who / what) | Support systems & data | Handoff to | Decision & owner | Evidence |
|---------|----------------|-----------|------------------------|------------------------|-----------|------------------|----------|
| T-10 | P-01 receives the observation | Observation: what is wrong, which rule, which proof, quotes | Product drafts the observation on fail or needs review | Evidence log | P-01 | none | Observation record |
| T-11 | P-01 decides | Fix / ignore with a reason | Product records the decision | Evidence log; ticketing system for an optional fix ticket *(V-12)* | none | Fix or ignore – P-01 | Decision record (who, when, why) |
| T-12 | P-01 fixes and refiles | Observation "in fix", then "closed" | Product rechecks on the next daily or requested run; closes only on pass | Document store (CSP); evidence log | P-02 | none | Recheck entry; closure record |

## 6. Stage: 5 Annual audit

| Step ID | Persona action | Frontstage | Backstage (who / what) | Support systems & data | Handoff to | Decision & owner | Evidence |
|---------|----------------|-----------|------------------------|------------------------|-----------|------------------|----------|
| T-13 | P-02 opens the audit-period evidence | Results, proof snapshots, quotes, observations and decisions for a period | Product filters the evidence log by period, product line and policy | Evidence log | none | none | Audit evidence view or export |
| T-14 | P-02 confirms closure and concludes | Observation history up to the passing recheck | – | Evidence log | Department lead (sign-off, outside QAC) | Compliant / open – P-02 | Audit conclusion *(format from the procedure, V-10)* |

## 7. Systems Overview

| System (business term) | Used in steps | Role in the service |
|------------------------|---------------|---------------------|
| Policy-to-rule skill | T-02 | Drafts rules from a policy text |
| Rule registry (in the QAC dashboard) | T-04, T-05, T-06, T-08 | Holds all rules, versions, approvals |
| QAC dashboard | T-04 – T-06, T-08 – T-14 | Where people upload rules, see status, decide and audit |
| Document store (CSP) | T-07, T-08, T-12 | The only place proof is filed and read |
| On-prem model | T-02, T-08 | Judgement checks and drafting, no external AI (V-22) |
| Text recognition for screenshots | T-08 | Reads proof filed as a screenshot *(not yet available, DEP-12)* |
| Evidence log | T-08 – T-14 | Every result, quote, decision and recheck |
| Ticketing system (Jira) | T-11 | Optional fix ticket *(V-12)* |

## 8. Open Questions

1. CSP place per rule: how folders are named and who creates them (Q-A28, DEP-13). Default: one folder per rule per product line. *(assumed – to be validated)*
2. How a captured file shows it is genuine and current (Q-A36). Default: capture date and capturer in the file name. *(assumed – to be validated)*
3. Whether the formal record lives in Archer instead of QAC (Q-B18). *(assumed – to be validated)*
