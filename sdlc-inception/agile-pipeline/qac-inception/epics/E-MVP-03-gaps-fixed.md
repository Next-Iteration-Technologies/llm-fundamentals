# E-MVP-03 – Owner sees and fixes gaps

> Status: Draft | Version 0.1 | 2026-11-13. Release: MVP. Type: Feature. *(to be validated)* = assumption, not yet confirmed.

## 1. Epic Hypothesis

For Product Owners who learn about gaps only at audit time, gap handling is a status view and an observation per failing rule that lets the owner decide fix or ignore and see the fix proven by a recheck. Unlike today's fix window after the audit, it works during the year and closes a gap only when the proof passes.

## 2. Outcome

- **Business outcome:** Gaps are found and closed during the year, and every closure is proven – G-02, G-04.
- **Leading indicator:** At least one observation goes from fail to closed on a passing recheck in the pilot.
- **What the persona can do afterwards:** See which rules are red, read why, decide fix or ignore, and watch the observation close after refiling.

## 3. Personas

- P-01 – The Product Owner – reads status, decides, fixes.

## 4. Journey Steps & Cards

| Step | Step name | Cards |
|------|-----------|-------|
| T-09 | See status | S-23 See status per rule |
| T-10 | Receive observation | S-26 See an observation for each fail or needs review |
| T-11 | Decide fix / ignore | S-28 Mark an observation fix or ignore with a reason |
| T-12 | Fix and recheck | S-31 See a fixed observation close after a passing recheck |

## 5. Scope

### 5.1 In Scope

- Status green / amber / red per rule for the pilot.
- An observation for each fail or needs review: what is wrong, which rule, which proof, quotes.
- Fix or ignore with a reason, recorded with who and when.
- Recheck on the next run; close on pass only.

### 5.2 Out of Scope

- Status per BP, product line, level and policy (S-24, Release 2).
- Email or Teams notification (S-27) and Jira fix tickets (S-29), Release 2.
- Reminders before due (S-25) and re-review of ignored observations (S-30), Later.

## 6. Acceptance Criteria (epic level)

**AC1 – Owner sees what is red**
Given the check gave fail for R-28(3)(g)-1
When the Product Owner opens the status view
Then R-28(3)(g)-1 is red and links to its observation

**AC2 – Observation explains the gap**
Given a rule has fail or needs review
When the Product Owner opens the observation
Then it states what is wrong, the rule, the proof checked and the quotes

**AC3 – Decision is recorded**
Given an open observation
When the Product Owner marks it ignore with the reason "not applicable to this BP"
Then the decision, reason, person and time are on record and the observation no longer counts as open

**AC4 – Closed only on a passing recheck**
Given an observation marked fix
When the corrected proof is filed and the next check passes
Then the observation is closed, and it stays open if the check still fails

## 7. Constraints

| Constraint | Source |
|------------|--------|
| Every decision recorded with who, when and why | Story map §4; PRD FR-A7 |
| Closure only on a passing check | PRD FR-A8 |

## 8. Dependencies

| Dependency | Type | Status |
|------------|------|--------|
| E-MVP-02 – verdicts exist | Epic | Open |
| Rules for "ignore": reason required? expiry? (Q-A6) | Decision | Open |

## 9. Risks & Assumptions

| Item | Type | Mitigation or validation |
|------|------|--------------------------|
| Owners do not open the dashboard without a notification | Risk | Watch usage in the pilot; email / Teams in Release 2 |
| "Ignore" needs a reason | Assumption | Validate Q-A6 |

## 10. Size

TBD *(to be validated)*

## 11. Open Questions

1. Does an ignored observation stay visible to the auditor (Q-A7, Q-C2)? Default: yes. *(assumed – to be validated)*
