# QAC – Release Plan

> Status: Draft | Version 0.1 | 2026-11-13. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`.

## 1. MVP Definition

- **Goal:** Show that a Product Owner learns about a missing or failing GDPR proof from a daily check and can prove the fix – G-02, G-04.
- **Learning goal:** Do written rules give the right verdicts on **real** proof filed in CSP (not POC-8's synthetic samples)? Do POs file proof in the agreed place?
- **What users can do:** The Control Designer uploads the reviewed GDPR rules for four duties; the Product Owner sees what proof each needs, files it in CSP, gets a verdict with quotes every morning, receives an observation for each fail or needs review, decides fix or ignore, and sees a fix closed after a passing recheck; the QC Auditor opens the evidence behind any result and follows an observation to closure.
- **Included cards:** S-01, S-02, S-05, S-07, S-08, S-11, S-13, S-15, S-17, S-18, S-19, S-20, S-23, S-26, S-28, S-31, S-32, S-35.
- **Manual in the MVP:** S-02 (rules come from POC-8, no skill run), S-05 (rules edited in the file), S-35 (the audit conclusion is recorded outside QAC).
- **Scope of the pilot:** policy GDPR; rules R-28(3)-1, R-30(2)-1, R-33(2)-1, R-28(3)(g)-1 (PRD A1h acceptance proposal); product line CSP; one pilot BP *(to be validated)*.
- **Explicitly not in the MVP:** the policy-to-rule skill; other policies; screenshots; the other 27 GDPR rules; Saperion and DIP; email / Teams notification; Jira fix tickets; approval workflow; reminders; the formal audit cycle.
- **Success criteria:** each of the four rules gives the expected verdict on real proof (PRD A1h); at least one observation goes from fail to closed on a passing recheck; the auditor can trace every result to its proof without opening CSP. Targets TBD.

## 2. Releases

| Release | Goal (G-IDs) | What users can do afterwards | Cards (S-IDs) | Metric | Target |
|---------|--------------|------------------------------|---------------|--------|--------|
| MVP | G-02, G-04 – a PO learns about a gap from the daily check and proves the fix | End to end for four GDPR duties on CSP | S-01, S-02, S-05, S-07, S-08, S-11, S-13, S-15, S-17 – S-20, S-23, S-26, S-28, S-31, S-32, S-35 | Share of the four rules with the expected verdict on real proof; observations closed on a passing recheck | TBD |
| Release 2 | G-01, G-03 – all GDPR duties and a second policy on all product lines, with less manual work | Draft rules from a policy text; all 31 GDPR rules incl. screenshots; all three product lines; status per BP / product line / policy; observations by email or Teams; Jira fix tickets; evidence export for the audit | S-03, S-04, S-06, S-09, S-10, S-12, S-14, S-16, S-21, S-22, S-24, S-27, S-29, S-33 | Hours of manual collection + verification in the next audit; number of policies checked | TBD |
| Later | G-02, G-04 – remind before due; support the formal audit | Reminders before dated proofs are due; re-review of ignored observations; an audit cycle with frozen rules and a recorded conclusion | S-25, S-30, S-34, S-36 | Days from missing proof to owner told; closures verified in the audit | TBD |

## 3. Sequencing Rationale

- **Risk first:** the biggest unknown is whether checks work on real proof in CSP (POC-8 used synthetic samples). The MVP tests exactly that on four rules.
- **Thin end to end:** the MVP crosses all fourteen steps, including the auditor's view, so value can be shown before any second policy is added.
- **Screenshots wait:** reading screenshots needs on-prem text recognition (DEP-12), so the MVP picks rules whose proof is a document or a downloaded file.
- **Policy-to-rule skill in Release 2:** GDPR rules already exist; the skill matters when the second policy arrives (G-03).
- **Formal audit later:** its procedure and record are unknown (V-10); building it earlier risks rework.

## 4. Dependencies

| Dependency | Needed for (release / S-IDs) | Owner | Status |
|------------|------------------------------|-------|--------|
| CSP read access and a CSP place per rule (DEP-05, DEP-13, Q-A28) | MVP – S-13, S-15, S-17 | Technical lead | Open |
| Registry contract fields agreed (O-6; v0.3 proposed) | MVP – S-07, S-08 | QAC PO | Open |
| Real proof for the four rules from the pilot BP, pseudonymised where needed (V-23) | MVP – S-15, S-18 | Product Owner (CSP) | Open |
| On-prem model available to the check (V-22) | MVP – S-18 | Technical lead | Open |
| On-prem text recognition for screenshots (DEP-12, Q-A30) | Release 2 – S-16 | Technical lead | Open |
| PO time to author and review rules (DEP-14) | Release 2 – S-03, S-12 | Department lead | Open |
| Policy texts beyond GDPR (DEP-15) | Release 2 – S-09 | CDP / LCO, LoDA team | Open |
| Formal audit procedure (V-10) | Later – S-34, S-36 | Department lead | Open |

## 5. Open Questions

1. Who is the pilot BP, and is its proof allowed in non-prod testing (V-23)? *(assumed – to be validated)*
2. Should a missing proof after its due date count as fail (Q-A37)? MVP keeps "needs review". *(assumed – to be validated)*
3. Which second policy comes first in Release 2 – an internal one (RISE, CDP) or ITSM? *(assumed – to be validated)*
