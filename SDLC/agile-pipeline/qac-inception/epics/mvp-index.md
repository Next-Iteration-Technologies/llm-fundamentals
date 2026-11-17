# QAC – Epics for MVP

> Status: Draft | Version 0.1 | 2026-11-13. *(to be validated)* = assumption, not yet confirmed.

## 1. Release

- **Release:** MVP
- **Release goal:** A Product Owner learns about a missing or failing GDPR proof from a daily check and can prove the fix – G-02, G-04.
- **Release metric:** Share of the four pilot rules with the expected verdict on real proof; observations closed on a passing recheck – targets TBD.

## 2. Epics

| Epic ID | Name | Type | Outcome | Steps spanned | Personas | File |
|---------|------|------|---------|---------------|----------|------|
| E-MVP-01 | GDPR rules live in the registry | Feature | The Control Designer sees the four reviewed GDPR rules live in the registry, with source policy, version and reviewer | T-01 – T-05 | P-03 | E-MVP-01-rules-live.md |
| E-MVP-02 | Proof filed and checked | Feature | The Product Owner files proof in CSP and gets a verdict with quotes for each rule, on request and every morning | T-06 – T-08 | P-01 | E-MVP-02-proof-checked.md |
| E-MVP-03 | Owner sees and fixes gaps | Feature | The Product Owner sees status, gets an observation for each gap, decides fix or ignore, and sees a fix closed on a passing recheck | T-09 – T-12 | P-01 | E-MVP-03-gaps-fixed.md |
| E-MVP-04 | Auditor follows the evidence | Feature | The QC Auditor opens the proof behind any result and follows an observation to closure | T-13 – T-14 | P-02 | E-MVP-04-audit-evidence.md |

**Why this cut:** journey segments (preference 1), each ending in a result one persona can see. No epic is a layer ("registry", "LLM", "CSP connector"): E-MVP-02, for example, covers the CSP place, the check, the model and the result screen together.

## 3. Card Coverage

| Card ID | Card | Step | Epic |
|---------|------|------|------|
| S-01 | Name the policy and version a rule set comes from | T-01 | E-MVP-01 |
| S-02 | Start from the reviewed POC-8 GDPR rules *(manual)* | T-02 | E-MVP-01 |
| S-05 | Edit rules in the rule file *(manual)* | T-03 | E-MVP-01 |
| S-07 | Upload a rule set | T-04 | E-MVP-01 |
| S-08 | See why an upload was rejected | T-04 | E-MVP-01 |
| S-11 | Record who reviewed a rule set | T-05 | E-MVP-01 |
| S-13 | See proof needed, CSP place and capturer per rule | T-06 | E-MVP-02 |
| S-15 | File a document or downloaded file as proof | T-07 | E-MVP-02 |
| S-17 | Run the check on request | T-08 | E-MVP-02 |
| S-18 | Get a verdict with quotes for each rule | T-08 | E-MVP-02 |
| S-19 | Get "needs review" when no proof is found | T-08 | E-MVP-02 |
| S-20 | Find fresh results every morning | T-08 | E-MVP-02 |
| S-23 | See status per rule | T-09 | E-MVP-03 |
| S-26 | See an observation for each fail or needs review | T-10 | E-MVP-03 |
| S-28 | Mark an observation fix or ignore with a reason | T-11 | E-MVP-03 |
| S-31 | See a fixed observation close after a passing recheck | T-12 | E-MVP-03 |
| S-32 | Open the evidence behind one result | T-13 | E-MVP-04 |
| S-35 | See an observation's history up to closure *(manual conclusion)* | T-14 | E-MVP-04 |

## 4. Open Questions

1. E-MVP-01 on its own gives value only to the Control Designer; the PO sees nothing until E-MVP-02. Accepted, because each epic still ends in a result its persona can check. *(assumed – to be validated)*
2. E-MVP-04 is small (two cards). It could merge into E-MVP-03, but it has a different persona and outcome, so it stays separate. *(assumed – to be validated)*
