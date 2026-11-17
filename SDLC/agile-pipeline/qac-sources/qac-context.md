# QAC – Product Context (research input)

> Facts about QAC (Quality Assurance and Compliance automation for LoDA), taken from the sources below. This is input for the SDLC skills, not a spine artifact. *(to be validated)* = written in a source but not confirmed; the V-nn ID points to the open entry in the validation log.
>
> Sources (all in `qac-proposal-prd/`, read on 2026-11-13; nothing copied here):
> - **PRD** – `analysis/prd/prd-2026-11-12.md` (working draft, approval needed)
> - **BC** – `artifacts/business-context.md`
> - **VL** – `analysis/validation-log.md` (V-01 to V-23, all "to validate")
> - **MoM 12 Oct**, **MoM 14 Oct**, **MoM 15 Oct**, **MoM 2 Nov** – `sources/meeting-notes/mom-oct-12-2026-4-30-pm.md`, `mom-oct-14-1-30-pm.md`, `mom-oct-15-4-30-pm.md`, `mom-2-11-2026-1-pm.md`
> - **Bidurin** – `sources/meeting-notes/mom-bidurin-oct-14-8-pm.md`; **Amina** – `amina-meeting-notes.md`; **Notes** – `notes.md`
>
> Not used as input: `done/` (superseded), `analysis/roadmap/` and `artifacts/stories/` (the existing plan; used only for the comparison in `qac-inception/run-notes.md`).

## 1. Scope

- QAC automates evidence collection and high-level verification of artifacts at three levels: project (demand / BP), product (product lines CSP, Saperion, DIP) and global (GDPR, DORA, RoPA, internal policies). (BC §1, §5.1; Notes)
- Two parts. **Part A** keeps evidence green all year (continuous review). **Part B** supports the annual formal audit and its record. (PRD §3)
- Part A now: a multi-policy rule registry plus a daily review that reads proof from **CSP only**. Monitoring source systems (SNOW, C4MB, RoPAdigital, email) and "pivots" is deferred to a later phase. (PRD A1f, DEC-13; assumes V-19)
- Part B is not defined yet: the formal procedure, stages and record rules must come from the regulations (V-10). (PRD B1)
- QAC is separate from DC (Demand & Consulting). DC makes sure artifacts exist and are stored; QAC reads them and keeps its own evidence log. (BC §1)
- Out of scope: creating documents; deciding which regulations apply; the final human sign-off; line-by-line content review. (PRD §4; BC §7, §9; Notes)

## 2. Roles

| Role | What they do | Source |
|------|--------------|--------|
| Artifact owner / Product Owner (PO), per product line | Keeps the product's artifacts up to date; today checks the checklist weekly from memory and creates the Jira card. Fills the audit sheet (links in column J, remarks). Fixes gaps. In the new model also captures proof into CSP and, since v12, generates rules with the policy-to-rule skill | Bidurin; MoM 15 Oct; PRD §5 |
| QC auditor (internal) | Ran last year's audit in levels L1 and L2: checks each artifact exists, is updated, follows the template, has a reviewer and a version history. Records observations and remarks | Amina; MoM 15 Oct |
| Control designer / rule author (LoDA team, policy owner, audit SME) | Collects the policies that apply and converts them into rules (private internal policies converted in-house). Reviews rules before QAC uses them | BC §3; PRD §3A, §5, DEC-01 |
| QAC Product Owner | Owns QAC: requirements, POCs, architecture input, Jira setup | BC §3 |
| Decision-maker / escalation (department lead) | Sets QAC scope (e.g. document creation out of scope), decides process changes such as a shared demand ID | Notes; MoM 14 Oct; PRD §8 |
| DC owner / DC team | Owns the demand flow; source of demand-level artifacts (BRD) | BC §1, §5.5 |
| Technical lead / infrastructure | CSP and Jira access, hosting, dev server | PRD §8 (DEP-05, DEP-06, DEP-07) |
| External auditor, Corporate Audit, BP as controller | May audit LoDA; the record must be good enough for an external auditor *(to be validated, V-11)* | PRD B1, Q-B4 |
| CDP / LCO, Legal | Advise, approve at onboarding, own group data-protection policy texts *(to be validated, V-16)* | VL V-16 |

## 3. Today's numbers

- **200 h or more** of manual audit work last year: evidence collection + verification, excluding document creation. This is the baseline. (BC §8; Notes, confirmed by the department lead; reconfirmed by the QAC PO 2026-11-13: "it's said to be even more than that")
- Parts of that effort, from the auditors: L1 ≈ 14 h + L2 ≈ 10 h = **≈ 24 h** QC review only; plus **2–3 h per product line** for the PO to fill the audit sheet (≈ 10 h for all). L3 (final closure check) was **never held**. (Amina; MoM 15 Oct) These cover only parts of the work, not the whole 200 h.
- Three product lines: CSP, Saperion (Classic), DIP. (BC §3, §5.5)
- About 144 applications in the master sheet. (PRD A1b)
- 20–25 demands; 20–25 service-delivery items. (MoM 2 Nov)
- Some documents were not reviewed or updated for about **two years**. (MoM 15 Oct)
- GDPR as the first worked example: **31 rules** – 6 stored documents, 24 captured file or screenshot, 1 produced by QAC. (PRD A1h)
- POC-8 trial: written rules gave consistent verdicts over 5 runs on 10 synthetic cases with an on-prem model; real CSP files not yet tried. (PRD A1f)

## 4. Gaps today

1. **No trigger or reminder.** Owners check the checklist weekly from memory. (Bidurin; BC §2)
2. **Global regulations not covered.** GDPR, DORA, RoPA were not in last year's audit. (MoM 15 Oct; BC §2)
3. **No traceability** from a demand or BP to downstream Jira stories and ServiceNow requests after handover. (MoM 14 Oct; DEP-08)
4. **Verification is manual, item by item**, and closure is not verified (L3 not held). (Amina)
5. **Several overlapping checklists** (QAC Checklist v3, Product Compliance v6.0, Compliance Checklist, Regulatory Register) with conflicting frequencies, e.g. UAM review, Build Book, log review. (BC §10 C3–C8)
6. **Proof is spread** across CSP, C4MB / Icertis, SNOW, LeanIX, mailboxes, file shares and Git. (PRD A1)
7. **Source texts missing** for RISE 2.0, A 17.4, A 22. (PRD Q-B20; V-09)
8. **No defined audit procedure or record** for the formal audit. (V-10)

## 5. Decisions so far

| Topic | Decision | Source |
|-------|----------|--------|
| What is automated | Evidence collection and verification; not document creation | Notes; BC §9 |
| Depth of checks | High-level verification, no line-by-line review | MoM 15 Oct; BC §7 |
| Tracking system | Jira is the single tracking system | MoM 14 Oct |
| Rules | The regulation → rules mapping is done before QAC by the LoDA team; QAC loads a rule registry | PRD DEC-01 |
| Registry start | POC-8 GDPR registry is the starting point; contract v0.1 agreed, v0.3 proposed | PRD DEC-02, §3A |
| Multi-policy | One registry holds rules from many policies; GDPR is the first acceptance set, not the boundary | PRD DEC-15 |
| Rule authoring | A policy-to-rule skill is built and shipped to POs; they review, edit and upload rules from the QAC dashboard | PRD DEC-16, RC-3 |
| Where proof is read | CSP only; people capture proof into the rule's CSP node | PRD DEC-13 *(working basis, V-19)* |
| When Part A runs | Daily on a schedule plus an explicit run per BP or rule set | PRD DEC-14 |
| Verdicts | pass / needs review / fail; no proof found → needs review, not fail; quote guard on every quote | PRD A1f, FR-A26, FR-A30 |
| Observations | AI drafts the observation; the owner decides fix or ignore *(TBC)* | PRD DEC-08 |
| Observation record | Tracked in QAC; a Jira ticket for the fix is suggested | PRD DEC-07 *(V-12)* |
| Formal audit | Separate from the daily review; procedure comes from the regulations, not last year's audit | PRD DEC-03, DEC-04 |
| Model | Local on-prem model, no external AI | VL V-22 |

## 6. Slicing signals

- Part A was narrowed on 12 Nov because monitoring source systems is hard; CSP-only is the thin path. (PRD "what changed")
- Acceptance proposal: start with the four POC-8 end-to-end rules (R-28(3)-1, R-30(2)-1, R-33(2)-1, R-28(3)(g)-1) on real captured files, then all 31. (PRD A1h)
- Screenshots need OCR or a vision model on-prem – a known risk (DEP-12, Q-A30).
- Part B depends on an unknown procedure (V-10), so it cannot be built in detail yet.
