# E-MVP-04 – Auditor follows the evidence

> Status: Draft | Version 0.1 | 2026-11-13. Release: MVP. Type: Feature. *(to be validated)* = assumption, not yet confirmed.

## 1. Epic Hypothesis

For QC Auditors who verify every item by hand and cannot see closure, the evidence view is a read-only view of each result and each observation's history that shows the proof, quotes and decisions behind it. Unlike today's L2 re-review, it shows closure without another full pass.

## 2. Outcome

- **Business outcome:** The auditor relies on checked evidence and sees closure – G-01, G-04.
- **Leading indicator:** The auditor traces every pilot result to its proof without opening CSP.
- **What the persona can do afterwards:** Open the proof behind any result and follow an observation from fail to closed.

## 3. Personas

- P-02 – The QC Auditor – reads evidence and observation history.

## 4. Journey Steps & Cards

| Step | Step name | Cards |
|------|-----------|-------|
| T-13 | Open audit evidence | S-32 Open the evidence behind one result |
| T-14 | Confirm closure | S-35 See an observation's history up to closure *(conclusion recorded outside QAC)* |

## 5. Scope

### 5.1 In Scope

- Read-only view of one result: proof snapshot, quotes, rule version, model, time.
- Observation history: verdicts, decision, recheck, closure, with who and when.

### 5.2 Out of Scope

- Evidence export for an audit period (S-33, Release 2).
- Audit cycle with frozen rules, formal record, sign-off (S-34, S-36, Later – V-10).

## 6. Acceptance Criteria (epic level)

**AC1 – Proof behind a result**
Given R-28(3)-1 shows pass
When the QC Auditor opens the result
Then they see the proof snapshot, the quotes, the rule version and when it was checked

**AC2 – Closure history**
Given an observation went from fail to fix to closed
When the QC Auditor opens it
Then each step is listed with who, when and the result of each recheck

**AC3 – Auditor cannot change evidence**
Given the QC Auditor views any result or observation
When they look for a way to edit it
Then none exists

## 7. Constraints

| Constraint | Source |
|------------|--------|
| Nothing in the evidence log is overwritten | Story map §4; PRD FR-B7 |

## 8. Dependencies

| Dependency | Type | Status |
|------------|------|--------|
| E-MVP-02 and E-MVP-03 – results and observations exist | Epic | Open |
| Auditor access model (FR-B10) | Decision | Open |

## 9. Risks & Assumptions

| Item | Type | Mitigation or validation |
|------|------|--------------------------|
| An auditor accepts a QAC result with a person's confirmation (Q-B7) | Assumption | Show the pilot evidence to the QC Auditor |

## 10. Size

TBD *(to be validated)*

## 11. Open Questions

1. Must the evidence log be impossible to change, and for how long is it kept (Q-A10, Q-B14)? *(assumed – to be validated)*
