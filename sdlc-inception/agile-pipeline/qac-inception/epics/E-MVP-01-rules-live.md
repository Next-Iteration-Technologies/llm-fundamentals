# E-MVP-01 – GDPR rules live in the registry

> Status: Draft | Version 0.1 | 2026-11-13. Release: MVP. Type: Feature. *(to be validated)* = assumption, not yet confirmed.

## 1. Epic Hypothesis

For Control Designers who must turn policy duties into checks, the GDPR rules in the registry are one versioned rule set in the QAC dashboard that holds the reviewed rules, their source policy and their reviewer. Unlike today's four spreadsheets, it rejects a rule that is incomplete and shows which version is live.

## 2. Outcome

- **Business outcome:** One reviewed, versioned GDPR rule set that later checks can cite – G-03, G-04.
- **Leading indicator:** The four pilot rules are uploaded and live, with source policy, version and reviewer shown.
- **What the persona can do afterwards:** Upload the rule file, see it accepted or rejected with reasons, and see the live version with who reviewed it.

## 3. Personas

- P-03 – The Control Designer – prepares, uploads and reviews the rules.

## 4. Journey Steps & Cards

| Step | Step name | Cards |
|------|-----------|-------|
| T-01 | Obtain policy text | S-01 Name the policy and version a rule set comes from |
| T-02 | Draft rules | S-02 Start from the reviewed POC-8 GDPR rules *(manual)* |
| T-03 | Review rules | S-05 Edit rules in the rule file *(manual)* |
| T-04 | Upload rules | S-07 Upload a rule set · S-08 See why an upload was rejected |
| T-05 | Approve rules | S-11 Record who reviewed a rule set |

## 5. Scope

### 5.1 In Scope

- Upload of a rule file for GDPR with the four pilot rules (R-28(3)-1, R-30(2)-1, R-33(2)-1, R-28(3)(g)-1).
- Check of every rule against the contract; rejection naming the rule and the field.
- A new registry version on each accepted upload; the source policy, its version and the reviewer shown.

### 5.2 Out of Scope

- Drafting rules from a policy text (S-03, Release 2).
- Editing or retiring single rules in the dashboard (S-06, S-10, Release 2).
- A second policy and policy filters (S-09, Release 2).
- An approval workflow before go-live (S-12, Release 2).

## 6. Acceptance Criteria (epic level)

**AC1 – Rule set goes live**
Given a GDPR rule file with the four pilot rules and every contract field filled
When the Control Designer uploads it and names the reviewer
Then the four rules are listed as the live GDPR rule set, with the source policy, version number and reviewer

**AC2 – Incomplete rule is stopped**
Given a rule file where one rule has no CSP place
When the Control Designer uploads it
Then nothing goes live, and the message names that rule and the missing field

**AC3 – Versions are kept**
Given a live rule set
When a corrected file is uploaded
Then it becomes the new live version and the previous version stays readable

**AC4 – No unreviewed rules**
Given a rule file without a reviewer named
When the Control Designer uploads it
Then it is not made live

## 7. Constraints

| Constraint | Source |
|------------|--------|
| Uploaded rules must meet the registry contract (v0.3, proposed) | Story map §4; PRD FR-A23 |
| No rule goes live unreviewed | Story map §4; PRD RC-4 |
| Every upload is recorded with who and when | Story map §4; PRD FR-A22 |

## 8. Dependencies

| Dependency | Type | Status |
|------------|------|--------|
| Contract fields agreed: which are mandatory (O-6) | Decision | Open |
| CSP place per rule named (Q-A28) – needed to fill the rule files | Decision | Open |

## 9. Risks & Assumptions

| Item | Type | Mitigation or validation |
|------|------|--------------------------|
| Contract v0.3 changes after the MVP starts | Risk | Spike on mandatory fields first (E-MVP-01-SP-01) |
| The POC-8 rules are accepted as "reviewed" for the pilot | Assumption | QAC PO confirms; reviewer named at upload |
| The reviewer may be the same person as the author | Assumption | Validate with Q-A32 |

## 10. Size

TBD *(to be validated)*

## 11. Open Questions

1. Is a rule set uploaded per policy (replace all GDPR rules) or rule by rule? Default: per policy file in the MVP. *(assumed – to be validated)*
