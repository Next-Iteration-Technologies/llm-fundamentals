# E-MVP-01 – GDPR rules live in the registry – User Stories

> Status: Draft | Version 0.1 | 2026-11-13. Sprint length: TBD. *(to be validated)* = assumption, not yet confirmed.

## 1. Epic Summary

- **Epic:** E-MVP-01 – GDPR rules live in the registry
- **Outcome:** The Control Designer sees the four reviewed GDPR rules live in the registry, with source policy, version and reviewer.
- **Personas:** P-03 The Control Designer

## 2. Story Overview

| Story ID | Title | Persona | Cards | Step | Split pattern | Type |
|----------|-------|---------|-------|------|---------------|------|
| E-MVP-01-SP-01 | Which rule fields are mandatory? | – | S-07, S-08 | T-04 | Spike | Spike |
| E-MVP-01-US-01 | Upload the GDPR rule file and see it live | P-03 | S-01, S-02, S-05, S-07 | T-01 – T-04 | Paths (basic path) | Story |
| E-MVP-01-US-02 | A rule with a missing field stops the upload | P-03 | S-08 | T-04 | Rules | Story |
| E-MVP-01-US-03 | A rule set goes live only with a named reviewer | P-03 | S-11 | T-05 | Rules | Story |
| E-MVP-01-US-04 | A corrected upload becomes the new version | P-03 | S-05, S-07 | T-03, T-04 | Paths (variation) | Story |

**Ready first:** E-MVP-01-US-01 once SP-01 has answered; it is the basic path with one visible result.

## 3. E-MVP-01-US-01 – Upload the GDPR rule file and see it live

**As** the Control Designer, **I want** to upload the reviewed GDPR rule file in the QAC dashboard and see its rules listed as live, **so that** every later check uses one known rule set instead of spreadsheets.

- **Cards / step:** S-01, S-02, S-05, S-07 / T-01 – T-04
- **Business rules:**
  - The rules come from the POC-8 GDPR registry, edited outside QAC (manual in the MVP) *(PRD DEC-02)*.
  - Each rule carries its policy tag *(PRD RC-8)*; the rule set names its source policy and the policy version.
  - The pilot set holds R-28(3)-1, R-30(2)-1, R-33(2)-1, R-28(3)(g)-1 *(PRD A1h; to be validated)*.

**Acceptance criteria**

**AC1 – Rules go live**
Given a rule file "GDPR – pilot" with the four rules, every mandatory field filled, source policy "GDPR (EU) 2016/679" and a reviewer named
When the Control Designer uploads it
Then the registry shows the GDPR rule set as live, version 1, with four rules and the source policy

**AC2 – Rule details are visible**
Given the GDPR rule set is live
When the Control Designer opens R-28(3)-1
Then they see its title "A DPA is in place before processing starts", source clause GDPR Art 28(3), proof kind, CSP place and who captures it

**AC3 – Upload is recorded**
Given an upload was accepted
When anyone opens the rule set history
Then it shows who uploaded it and when

**AC4 – Wrong file type**
Given a file that is not a rule file (e.g. a PDF of the policy)
When the Control Designer uploads it
Then nothing goes live and the message says the file is not a rule file

- **Notes & assumptions:** The mandatory fields come from SP-01. The file format is the POC-8 rule format extended with contract v0.3 fields *(to be validated)*.
- **Dependencies:** E-MVP-01-SP-01
- **Estimate:** TBD

**INVEST check**

| I | N | V | E | S | T |
|---|---|---|---|---|---|
| ✅ | ✅ | ✅ one live rule set | ✅ after SP-01 | ✅ | ✅ |

## 4. E-MVP-01-US-02 – A rule with a missing field stops the upload

**As** the Control Designer, **I want** an upload with an incomplete rule to be rejected with the rule and field named, **so that** no rule goes live that QAC cannot check.

- **Cards / step:** S-08 / T-04
- **Business rules:** Every uploaded rule is checked against the contract; a missing mandatory field rejects the upload *(PRD FR-A23)*. The whole file is rejected, not only the bad rule *(to be validated)*.

**Acceptance criteria**

**AC1 – Missing field named**
Given a GDPR rule file where R-30(2)-1 has no CSP place
When the Control Designer uploads it
Then nothing goes live and the message says "R-30(2)-1: CSP place is missing"

**AC2 – Several problems listed together**
Given a file where two rules each miss a field
When the Control Designer uploads it
Then the message lists both rules and both fields

**AC3 – Live set unchanged**
Given a live GDPR rule set, version 1
When a rejected upload happens
Then version 1 stays live and unchanged

- **Notes & assumptions:** "To confirm" written in a field counts as filled, because the policy-to-rule skill writes it where the policy gives no value *(PRD A1g; to be validated)*.
- **Dependencies:** E-MVP-01-SP-01, E-MVP-01-US-01
- **Estimate:** TBD

**INVEST check**

| I | N | V | E | S | T |
|---|---|---|---|---|---|
| ❌ needs US-01's upload | ✅ | ✅ | ✅ after SP-01 | ✅ | ✅ |

## 5. E-MVP-01-US-03 – A rule set goes live only with a named reviewer

**As** the Control Designer, **I want** the upload to require the name of the person who reviewed the rules, **so that** no unreviewed rule is used and it is on record who reviewed each version.

- **Cards / step:** S-11 / T-05
- **Business rules:** A person from the LoDA team has reviewed the rules before QAC uses them *(PRD RC-4, DEC-01)*. In the MVP the reviewer is named at upload; an approval step comes in Release 2 (S-12).

**Acceptance criteria**

**AC1 – Reviewer recorded**
Given a valid GDPR rule file
When the Control Designer uploads it and names the reviewer
Then the live version shows the reviewer's name and the upload time

**AC2 – No reviewer, not live**
Given a valid GDPR rule file
When the Control Designer uploads it without naming a reviewer
Then it is not made live and the message asks for the reviewer

- **Notes & assumptions:** Whether the reviewer may be the uploader is open (Q-A32); the MVP allows it *(to be validated)*.
- **Dependencies:** E-MVP-01-US-01
- **Estimate:** TBD

**INVEST check**

| I | N | V | E | S | T |
|---|---|---|---|---|---|
| ❌ needs US-01's upload | ✅ | ✅ | ✅ | ✅ | ✅ |

## 6. E-MVP-01-US-04 – A corrected upload becomes the new version

**As** the Control Designer, **I want** a corrected rule file to become the next live version while the previous one stays readable, **so that** later results can say which rule version they used.

- **Cards / step:** S-05, S-07 / T-03, T-04
- **Business rules:** The registry and each rule carry a version *(PRD RC-6)*. What happens to verdicts given under the old version is open (Q-A33).

**Acceptance criteria**

**AC1 – New version live**
Given GDPR rule set version 1 is live
When the Control Designer uploads a corrected file with a reviewer named
Then version 2 is live and version 1 is listed as previous

**AC2 – Previous version readable**
Given version 2 is live
When the Control Designer opens version 1
Then they can read its rules, reviewer and upload time, but cannot make it live by editing it

**AC3 – Change is visible**
Given version 2 changed the threshold text of R-33(2)-1
When the Control Designer compares the versions
Then the changed rule is marked *(to be validated – a full field-by-field compare may be Release 2, S-10)*

- **Notes & assumptions:** Single-rule edit and retire are Release 2 (S-06, S-10).
- **Dependencies:** E-MVP-01-US-01, E-MVP-01-US-03
- **Estimate:** TBD

**INVEST check**

| I | N | V | E | S | T |
|---|---|---|---|---|---|
| ❌ needs US-01 | ✅ | ✅ | ✅ | ✅ | ✅ |

## 7. Spikes

| Spike ID | Question to answer | Timebox | Unblocks |
|----------|--------------------|---------|----------|
| E-MVP-01-SP-01 | Which contract fields are mandatory for the pilot rules, and how is a CSP place written (O-6, Q-A28)? Output: a field list the QAC PO signs off | 2 days *(to be validated)* | US-01, US-02 |

## 8. Coverage

### 8.1 Cards → Stories

| Card ID | Card | Stories |
|---------|------|---------|
| S-01 | Name the policy and version a rule set comes from | US-01 |
| S-02 | Start from the reviewed POC-8 GDPR rules *(manual)* | US-01 |
| S-05 | Edit rules in the rule file *(manual)* | US-01, US-04 |
| S-07 | Upload a rule set | US-01, US-04 |
| S-08 | See why an upload was rejected | US-02 |
| S-11 | Record who reviewed a rule set | US-03 |

### 8.2 Epic Acceptance Criteria → Story Criteria

| Epic AC | Covered by |
|---------|-----------|
| AC1 – Rule set goes live | US-01 AC1, AC2; US-03 AC1 |
| AC2 – Incomplete rule is stopped | US-02 AC1 – AC3 |
| AC3 – Versions are kept | US-04 AC1, AC2 |
| AC4 – No unreviewed rules | US-03 AC2 |

## 9. Open Questions

1. Is the whole file rejected when one rule fails, or only that rule? Default: whole file, so a rule set is never half live. *(assumed – to be validated)*
2. Does a new version re-run checks already given (Q-A33)? Not in this epic; it affects E-MVP-02. *(assumed – to be validated)*
