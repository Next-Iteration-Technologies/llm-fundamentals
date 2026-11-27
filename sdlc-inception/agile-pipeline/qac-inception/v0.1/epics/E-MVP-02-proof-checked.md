# E-MVP-02 – Proof filed and checked

> Status: Draft | Version 0.1 | 2026-11-13. Release: MVP. Type: Feature. *(to be validated)* = assumption, not yet confirmed.

## 1. Epic Hypothesis

For Product Owners who must show proof for each GDPR duty, the proof check is a daily and on-request review of the proof filed in CSP that gives pass, needs review or fail with quotes from the proof. Unlike today's audit sheet checked once a year, it tells the owner every morning which proof holds and why.

## 2. Outcome

- **Business outcome:** Proof for the four pilot rules is checked without anyone opening each link – G-01, G-02.
- **Leading indicator:** Each of the four rules gives the expected verdict on real proof from the pilot BP.
- **What the persona can do afterwards:** See what proof each rule needs and where, file it in CSP, start a check, and find results every morning.

## 3. Personas

- P-01 – The Product Owner – files proof and reads the verdicts.

## 4. Journey Steps & Cards

| Step | Step name | Cards |
|------|-----------|-------|
| T-06 | See proof needed | S-13 See proof needed, CSP place and capturer per rule |
| T-07 | File proof | S-15 File a document or downloaded file as proof |
| T-08 | Check proof | S-17 Run the check on request · S-18 Get a verdict with quotes · S-19 Get "needs review" when no proof is found · S-20 Find fresh results every morning |

## 5. Scope

### 5.1 In Scope

- A list of the live rules with proof kind, CSP place, who captures and when.
- Checking documents and downloaded files filed in the rule's CSP place, for CSP and the pilot BP.
- Verdicts pass / needs review / fail with verified quotes; "needs review" when nothing is filed.
- A run on request and a daily run.

### 5.2 Out of Scope

- Screenshots (S-16, Release 2 – needs text recognition, DEP-12).
- Runs per BP and other product lines (S-21, S-22, Release 2).
- Observations and status views (E-MVP-03).

## 6. Acceptance Criteria (epic level)

**AC1 – Owner knows where proof goes**
Given the GDPR rule set is live
When the Product Owner opens the rule list
Then each rule shows the proof needed, its CSP place and who captures it

**AC2 – Filed proof gets a verdict with quotes**
Given an executed DPA for the pilot BP is filed in the CSP place of R-28(3)-1
When the Product Owner runs the check
Then R-28(3)-1 shows pass, with quotes that appear word for word in the DPA

**AC3 – Missing proof is not a fail**
Given nothing is filed for R-30(2)-1
When the check runs
Then R-30(2)-1 shows needs review with "no proof found"

**AC4 – Results are fresh each morning**
Given proof was added during the day
When the Product Owner opens QAC the next morning
Then the result reflects the new proof and shows when it was checked

**AC5 – Every result is logged**
Given any check has run
When anyone looks at a result
Then the proof snapshot, quotes, rule version, model and run type are on record

## 7. Constraints

| Constraint | Source |
|------------|--------|
| CSP only; proof read without change | Story map §4; PRD DEC-13, FR-A2 |
| Quote guard; precedence fail > needs review > pass | Story map §4; PRD FR-A28, FR-A30 |
| Full evidence-log entry for every result | Story map §4; PRD FR-A31 |
| On-prem model only | Story map §4; V-22 |

## 8. Dependencies

| Dependency | Type | Status |
|------------|------|--------|
| E-MVP-01 – live rules | Epic | Open |
| CSP read access and CSP places per rule (DEP-05, DEP-13) | System | Open |
| Real proof for the pilot BP, allowed for testing (V-23) | Team | Open |
| On-prem model reachable (V-22) | System | Open |

## 9. Risks & Assumptions

| Item | Type | Mitigation or validation |
|------|------|--------------------------|
| Real proof is messier than POC-8's synthetic samples | Risk | The MVP's learning goal; compare verdicts with a person's judgement |
| A downloaded ticket or email export is readable as text | Assumption | Try one export per proof kind early |
| The model's verdicts vary between runs (POC-8: not fully repeatable) | Risk | Measure consistency, do not assume it |

## 10. Size

TBD *(to be validated)*

## 11. Open Questions

1. When does the daily run happen, and who may start a run on request (Q-A34)? Default: early morning; any PO for their product line. *(assumed – to be validated)*
