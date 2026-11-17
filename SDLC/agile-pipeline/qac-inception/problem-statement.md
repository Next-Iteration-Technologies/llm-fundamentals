# QAC – Problem Statement

> Status: Draft | Version 0.2 | 2026-11-16. Redone after the 12 Nov roadmap meeting; v0.1 is in `v0.1/`. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`; **MoM 12 Nov** = `../qac-sources/qac-roadmap-2026-11-12.md`. `as-is-journey.md` is still v0.1, so the "Journey steps" column below is filled only for themes that already existed.

## 1. Problem Statement

The LoDA Manager and the teams that report to him need each piece of work to show its owner, as it starts, what the processes and policies require of it, and to show later whether that was done. Today owners have to know and remember the requirements themselves. The manager can find gaps only through Excel sheets, emails and discussions, and the yearly audit. *(User input; MoM 12 Nov 6:12, 10:47, 19:50)*

### 1.1 Examples (illustrative, they can change)

| Work item | What the owner should be told when it appears | Source |
|---|---|---|
| New demand | The steps and documents the demand process requires | MoM 12 Nov 10:47 |
| Work about to move to development | The design or solution document must exist first | MoM 12 Nov 10:47 |
| Work about to move to testing | The test cases must be approved first | MoM 12 Nov 10:47 |
| Patch story | What the patch process and policies require *(to be validated)* | User input |
| Breach or incident card | The required response, documents and deadline *(to be validated)* | User input; BC §6.2 |

First scope: the steps of the DC (demand and consulting) process only. *(User input, 2026-11-16)*

### 1.2 What it costs today

- About 200 h a year of manual audit work. *(BC §8)*
- Some documents are unreviewed for about two years. *(MoM 15 Oct)*
- GDPR, DORA and RoPA are unchecked. *(BC §2)*

## 2. Pain Point Themes (ranked)

Ranking of themes 1, 2 and 5 is by the LoDA Manager's stated priorities; there are no frequency or severity numbers for them. *(to be validated)*

| Rank | Theme | Pain points (IDs) | Journey steps | Frequency | Severity | Evidence |
|------|-------|-------------------|---------------|-----------|----------|----------|
| 1 | **New.** Owners are not told what a piece of work requires when it starts | PP-01-06 | – (as-is not yet redone) | Continuous *(to be validated)* | High – stated priority *(to be validated)* | MoM 12 Nov 6:12, 10:47 |
| 2 | **New.** Nobody can see whether the processes are followed | PP-04-01, PP-04-02, PP-04-06 | – (as-is not yet redone) | Continuous | High – stated priority *(to be validated)* | MoM 12 Nov 19:50, 22:12 |
| 3 | Evidence is collected and verified by hand, once a year | PP-01-02, PP-02-01, PP-01-05, PP-04-03 | A-06, A-07 | High – every audit | High – 200 h or more | BC §8; Amina; MoM 15 Oct; MoM 12 Nov 57:17 |
| 4 | Gaps are found late and nobody is reminded | PP-01-01, PP-01-03 | A-04, A-07, A-09 | High – weekly | High – documents ≈ 2 years old | Bidurin; MoM 15 Oct |
| 5 | **New.** Duties with no document, and proof that may be empty, are not checked | PP-04-04, PP-04-05 | – (as-is not yet redone) | Continuous | High – regulatory and process duties unproven *(to be validated)* | MoM 12 Nov 17:16–18:16, 43:03 |
| 6 | Global policy duties are not covered or checkable | PP-01-04, PP-02-03, PP-03-01, PP-03-03 | A-01, A-02, A-04, A-07 | Continuous | High – regulatory | MoM 15 Oct; BC §2; PRD §3A |
| 7 | Closure is not verified and the record is informal | PP-02-02, PP-02-05 | A-08, A-10, A-11 | Every audit | Medium – L3 not held | Amina; PRD B1 |
| 8 | Rules are scattered, conflicting and unversioned | PP-03-02, PP-03-04 | A-02 | Continuous | Medium | BC §10 C3–C8 |
| 9 | Evidence cannot be traced to the demand or BP | PP-02-04 | A-07 | Per demand | Medium *(to be validated)* | MoM 14 Oct; DEP-08 |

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
| How the LoDA Manager tracks process adherence today | Excel sheets, emails and discussions; no number | MoM 12 Nov 19:50 |
| Applications in operation | About 145 *(his estimate)* | MoM 12 Nov 59:04 |
| Share of daily work that is new demands and development until handover | About 30–40% *(his estimate)* | MoM 12 Nov 59:50 |

*The L1 / L2 and audit-sheet figures cover only parts of the work; the confirmed total is 200 h or more.*

## 4. Impact of Not Solving It

- Owners keep relying on memory for what each piece of work requires, so requirements are missed until the audit. *(MoM 12 Nov 10:47; Bidurin)*
- The manager stays without a view of what is followed and what is missing. *(MoM 12 Nov 19:50)*
- Audit effort stays at 200 h or more and grows with each policy added. *(BC §8; growth to be validated)*
- Documents stay out of date for years without anyone noticing. *(MoM 15 Oct)*
- GDPR and other global duties remain unproven, a risk in any external or BP audit. *(BC §2; PRD A1h rule 31)*

## 5. How Might We

1. How might we tell an owner, when a piece of work starts, what the processes and policies require of it?
2. How might we show the manager, for all open work, what is done, what is missing and what comes next?
3. How might we find proof that exists but is empty or wrong, and cover duties that have no document?
4. How might we collect and check evidence continuously instead of once a year?
5. How might we tell an owner about a missing or failing proof while there is still time to fix it?
6. How might we turn a policy text into rules that can be checked, without rewriting spreadsheets?
7. How might we show an auditor that a gap was closed without another full review?
8. How might we keep one set of rules that every checklist and audit agrees on?

## 6. Open Questions

1. Theme 9 (traceability to demand / BP) needs a process change outside QAC (PRD §11, U-P1). Default: keep it on the problem list, not in the first scope. *(assumed – to be validated)*
2. The statement covers both policy duties (GDPR) and process steps (DC). Two members of the build team said they were confused about whether these are one problem or two (MoM 12 Nov 1:06:58). Default: one problem, two sources of rules. *(assumed – to be validated)*
3. Where themes 1, 2 and 5 rank against the existing themes. Default: above them, by the LoDA Manager's priorities. *(assumed – to be validated)*
4. PRD decision DEC-13 (CSP only; Jira pivots in a later phase) is overturned by this meeting: Jira events are the main trigger. *(assumed – to be validated with the PRD owner)*
5. The as-is journey (`as-is-journey.md`) is still v0.1 and covers only the yearly audit. The journey steps for themes 1, 2 and 5 are not yet mapped.
