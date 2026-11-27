# QAC – User Story Map

> Status: Draft | Version 0.1 | 2026-11-13. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`.

## 1. Backbone

| Activity (stage) | 1 Rules ready | 1 Rules ready | 1 Rules ready | 1 Rules ready | 1 Rules ready | 2 Proof filed | 2 Proof filed | 3 Daily check | 3 Daily check | 4 Fix | 4 Fix | 4 Fix | 5 Annual audit | 5 Annual audit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Step** | T-01 Obtain policy text | T-02 Draft rules | T-03 Review rules | T-04 Upload rules | T-05 Approve rules | T-06 See proof needed | T-07 File proof | T-08 Check proof | T-09 See status | T-10 Receive observation | T-11 Decide fix / ignore | T-12 Fix and recheck | T-13 Open audit evidence | T-14 Confirm closure |
| **Persona** | P-03 | P-03 | P-03 | P-03 | P-03 | P-01 | P-01 | P-01 | P-01 | P-01 | P-01 | P-01 | P-02 | P-02 |

## 2. Map

Cards under each step, most essential first. Shown in three column groups for width; release lines cut across all fourteen steps.

**Stage 1 – Rules ready**

| Release | T-01 | T-02 | T-03 | T-04 | T-05 |
|---------|------|------|------|------|------|
| **MVP** | S-01 Name the policy and version a rule set comes from | S-02 Start from the reviewed POC-8 GDPR rules *(manual in this release)* | S-05 Edit rules in the rule file *(manual in this release)* | S-07 Upload a rule set · S-08 See why an upload was rejected | S-11 Record who reviewed a rule set |
| ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ |
| **Release 2** | – | S-03 Generate draft rules from a policy text · S-04 See "to confirm" on missing values | S-06 Edit a rule in the dashboard | S-09 Add rules from a second policy and filter by policy · S-10 Retire a rule and see its history | S-12 Approve a rule set before it goes live |

**Stages 2–3 – Proof filed, daily check**

| Release | T-06 | T-07 | T-08 | T-09 |
|---------|------|------|------|------|
| **MVP** | S-13 See proof needed, CSP place and capturer per rule | S-15 File a document or downloaded file as proof | S-17 Run the check on request · S-18 Get a verdict with quotes · S-19 Get "needs review" when no proof is found · S-20 Find fresh results every morning | S-23 See status per rule |
| ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ |
| **Release 2** | S-14 See the rules that apply to a chosen BP | S-16 File a screenshot as proof | S-21 Run the check for one BP · S-22 Check proof for all three product lines | S-24 See status per BP, product line, level and policy |
| ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ |
| **Later** | – | – | – | S-25 Get a reminder before a dated proof is due |

**Stages 4–5 – Fix, annual audit**

| Release | T-10 | T-11 | T-12 | T-13 | T-14 |
|---------|------|------|------|------|------|
| **MVP** | S-26 See an observation for each fail or needs review | S-28 Mark an observation fix or ignore with a reason | S-31 See a fixed observation close after a passing recheck | S-32 Open the evidence behind one result | S-35 See an observation's history up to closure *(conclusion recorded outside QAC – manual in this release)* |
| ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ |
| **Release 2** | S-27 Get observations by email or Teams | S-29 Raise a Jira ticket for a fix | – | S-33 Export the evidence for an audit period | – |
| ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ | ─ ─ ─ |
| **Later** | – | S-30 Review ignored observations again | – | S-34 Open an audit cycle with frozen rules and an evidence snapshot | S-36 Record the audit conclusion and sign-off in QAC |

## 3. Card List

| Card ID | Card (verb + object) | Step | Persona | Path | Capability | Release | Manual in this release? |
|---------|----------------------|------|---------|------|------------|---------|-------------------------|
| S-01 | Name the policy and version a rule set comes from | T-01 | P-03 | Basic | C-02 | MVP | No |
| S-02 | Start from the reviewed POC-8 GDPR rules | T-02 | P-03 | Basic | C-01 | MVP | Yes – no skill run; rules exist from POC-8 |
| S-03 | Generate draft rules from a policy text | T-02 | P-03 | Basic | C-01 | Release 2 | No |
| S-04 | See "to confirm" on every value the policy does not give | T-02 | P-03 | Variation | C-01 | Release 2 | No |
| S-05 | Edit rules in the rule file | T-03 | P-03 | Basic | C-01 | MVP | Yes – edited outside QAC |
| S-06 | Edit a rule in the dashboard | T-03 | P-03 | Variation | C-02 | Release 2 | No |
| S-07 | Upload a rule set | T-04 | P-03 | Basic | C-02 | MVP | No |
| S-08 | See why an upload was rejected | T-04 | P-03 | Exception | C-02 | MVP | No |
| S-09 | Add rules from a second policy and filter by policy | T-04 | P-03 | Variation | C-02 | Release 2 | No |
| S-10 | Retire a rule and see its history | T-04 | P-03 | Variation | C-02 | Release 2 | No |
| S-11 | Record who reviewed a rule set | T-05 | P-03 | Basic | C-02 | MVP | No |
| S-12 | Approve a rule set before it goes live | T-05 | P-03 | Basic | C-02 | Release 2 | No |
| S-13 | See proof needed, CSP place and capturer per rule | T-06 | P-01 | Basic | C-03 | MVP | No |
| S-14 | See the rules that apply to a chosen BP | T-06 | P-01 | Variation | C-03 | Release 2 | No |
| S-15 | File a document or downloaded file as proof | T-07 | P-01 | Basic | C-03 | MVP | No (done in CSP) |
| S-16 | File a screenshot as proof | T-07 | P-01 | Variation | C-03 | Release 2 | No |
| S-17 | Run the check on request | T-08 | P-01 | Basic | C-04 | MVP | No |
| S-18 | Get a verdict with quotes for each rule | T-08 | P-01 | Basic | C-04 | MVP | No |
| S-19 | Get "needs review" when no proof is found | T-08 | P-01 | Exception | C-04 | MVP | No |
| S-20 | Find fresh results every morning | T-08 | P-01 | Basic | C-04 | MVP | No |
| S-21 | Run the check for one BP | T-08 | P-01 | Variation | C-04 | Release 2 | No |
| S-22 | Check proof for all three product lines | T-08 | P-01 | Variation | C-04 | Release 2 | No |
| S-23 | See status per rule | T-09 | P-01 | Basic | C-06 | MVP | No |
| S-24 | See status per BP, product line, level and policy | T-09 | P-01 | Variation | C-06 | Release 2 | No |
| S-25 | Get a reminder before a dated proof is due | T-09 | P-01 | Variation | C-06 | Later | No |
| S-26 | See an observation for each fail or needs review | T-10 | P-01 | Basic | C-05 | MVP | No |
| S-27 | Get observations by email or Teams | T-10 | P-01 | Variation | C-05 | Release 2 | No |
| S-28 | Mark an observation fix or ignore with a reason | T-11 | P-01 | Basic | C-05 | MVP | No |
| S-29 | Raise a Jira ticket for a fix | T-11 | P-01 | Variation | C-05 | Release 2 | No |
| S-30 | Review ignored observations again | T-11 | P-01 | Exception | C-05 | Later | No |
| S-31 | See a fixed observation close after a passing recheck | T-12 | P-01 | Basic | C-05 | MVP | No |
| S-32 | Open the evidence behind one result | T-13 | P-02 | Basic | C-07 | MVP | No |
| S-33 | Export the evidence for an audit period | T-13 | P-02 | Variation | C-07 | Release 2 | No |
| S-34 | Open an audit cycle with frozen rules and an evidence snapshot | T-13 | P-02 | Variation | C-07 | Later | No |
| S-35 | See an observation's history up to closure | T-14 | P-02 | Basic | C-07 | MVP | Yes – the audit conclusion is recorded outside QAC |
| S-36 | Record the audit conclusion and sign-off in QAC | T-14 | P-02 | Basic | C-07 | Later | No |

## 4. Constraints (cross-cutting, not cards)

| Constraint | Applies to | Source |
|------------|-----------|--------|
| Proof is read from CSP only, never from source systems | T-07, T-08, T-12 | PRD DEC-13 *(V-19)* |
| Every quote must appear word for word in the proof; a pass needs every quote verified | T-08 | PRD FR-A30 |
| Precedence fail > needs review > pass is fixed, not left to the model | T-08 | PRD FR-A28 |
| Every result is logged with proof snapshot, quotes, input hash, prompt, model, rule version and run type | T-08 – T-14 | PRD FR-A31 |
| Proof is read without being changed | T-08 | PRD FR-A2 |
| On-prem model only; no external AI | T-02, T-08 | VL V-22 |
| Every decision is recorded with who, when and why; nothing is overwritten | T-05, T-11, T-12, T-14 | PRD FR-A7, FR-B7 |
| No rule goes live unreviewed | T-04, T-05 | PRD RC-4 |
| Uploaded rules must meet the registry contract (v0.3, proposed) | T-04 | PRD §3A, FR-A23 |

## 5. Open Questions

1. MVP rule set: the four POC-8 end-to-end rules (R-28(3)-1, R-30(2)-1, R-33(2)-1, R-28(3)(g)-1) on one product line (CSP) and one pilot BP. All four can be proved with a document or a downloaded file, so no screenshot reading is needed. *(assumed – to be validated)*
2. S-20 (daily run) is in the MVP because DEC-14 decides daily plus on request; if the schedule is a risk, it can move to Release 2 without breaking the walking skeleton (S-17 covers T-08). *(assumed – to be validated)*
3. The deferred pivot phase (DEC-13) is not on the map; it will add steps to the to-be journey when it returns.
