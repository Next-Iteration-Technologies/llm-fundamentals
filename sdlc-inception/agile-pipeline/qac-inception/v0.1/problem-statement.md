# QAC – Problem Statement

> Status: Draft | Version 0.1 | 2026-11-13. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`.

## 1. Problem Statement

The Product Owner and the QC Auditor need a way to know, at any time, whether the proof each policy requires exists and is current, because proof is only looked at once a year, item by item, by hand *(Amina; MoM 15 Oct)*. Today owners check the checklist from memory, the auditor verifies every link manually and the final closure check is never reached, which costs about 200 h a year *(BC §8)*, lets documents go unreviewed for about two years *(MoM 15 Oct)* and leaves GDPR, DORA and RoPA unchecked *(BC §2)*.

## 2. Pain Point Themes (ranked)

| Rank | Theme | Pain points (IDs) | Journey steps | Frequency | Severity | Evidence |
|------|-------|-------------------|---------------|-----------|----------|----------|
| 1 | Evidence is collected and verified by hand, once a year | PP-01-02, PP-02-01, PP-01-05 | A-06, A-07 | High – every audit | High – 200 h or more | BC §8; Amina; MoM 15 Oct |
| 2 | Gaps are found late and nobody is reminded | PP-01-01, PP-01-03 | A-04, A-07, A-09 | High – weekly | High – documents ≈ 2 years old | Bidurin; MoM 15 Oct |
| 3 | Global policy duties are not covered or checkable | PP-01-04, PP-02-03, PP-03-01, PP-03-03 | A-01, A-02, A-04, A-07 | Continuous | High – regulatory | MoM 15 Oct; BC §2; PRD §3A |
| 4 | Closure is not verified and the record is informal | PP-02-02, PP-02-05 | A-08, A-10, A-11 | Every audit | Medium – L3 not held | Amina; PRD B1 |
| 5 | Rules are scattered, conflicting and unversioned | PP-03-02, PP-03-04 | A-02 | Continuous | Medium | BC §10 C3–C8 |
| 6 | Evidence cannot be traced to the demand or BP | PP-02-04 | A-07 | Per demand | Medium *(to be validated)* | MoM 14 Oct; DEP-08 |

## 3. Baseline Facts

| Fact | Value | Source |
|------|-------|--------|
| Manual audit work last year (collection + verification) | 200 h or more (confirmed) | BC §8; Notes; QAC PO 2026-11-13 |
| QC review effort (L1 + L2) | ≈ 24 h (14 h + 10 h) | Amina |
| PO effort to fill the audit sheet | 2–3 h per product line, ≈ 10 h total | MoM 15 Oct |
| Final closure check (L3) | Not held | Amina |
| Global regulations in last year's audit | 0 (GDPR, DORA, RoPA not covered) | MoM 15 Oct |
| Product lines | 3 (CSP, Saperion, DIP) | BC §5.5 |
| GDPR rules written so far | 31 | PRD A1h |
| Checklists in use | 4 (QAC v3, v6.0, Compliance Checklist, Register) | BC Sources |

*The L1 / L2 and audit-sheet figures cover only parts of the work; the confirmed total is 200 h or more.*

## 4. Impact of Not Solving It

- Audit effort stays at 200 h or more and grows with each policy added. *(BC §8; growth to be validated)*
- Documents stay out of date for years without anyone noticing. *(MoM 15 Oct)*
- GDPR and other global duties remain unproven, a risk in any external or BP audit. *(BC §2; PRD A1h rule 31)*

## 5. How Might We

1. How might we collect and check evidence continuously instead of once a year?
2. How might we tell an owner about a missing or failing proof while there is still time to fix it?
3. How might we turn a policy text into rules that can be checked, without rewriting spreadsheets?
4. How might we show an auditor that a gap was closed without another full review?
5. How might we keep one set of rules that every checklist and audit agrees on?

## 6. Open Questions

1. Theme 6 (traceability to demand / BP) needs a process change outside QAC (PRD §11, U-P1). Default: keep it on the problem list, not in the first scope. *(assumed – to be validated)*
