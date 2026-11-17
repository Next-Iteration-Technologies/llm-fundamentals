# QAC pipeline run – notes

> 2026-11-13. The spine skills from `../skills/` were run once, straight through, on the QAC context in `qac-proposal-prd` (read only). Input fact sheet: `../qac-sources/qac-context.md`. Outputs are in this folder. Nothing was asked of the user during the run; every place a skill says "confirm with the user" is listed in §1.

## 1. Choices made without the user (to review)

| Skill step | Choice | Alternatives not taken |
|------------|--------|------------------------|
| discovery-users 2 – stakeholder map | 11 groups, by role, no personal names. Control Designers kept separate from POs | Merge P-03 into P-01, since v12 makes POs generate rules (DEC-16) |
| discovery-users 3 – persona selection | 3 primary personas: Product Owner, QC Auditor, Control Designer | A 4th persona for the external auditor (role unknown, V-11) |
| as-is-journey 1 – scenario | One shared journey across three personas: from a policy that applies to an audit conclusion | One journey per persona; or Part A only |
| as-is-journey 4 – baseline | Showed both 200 h and ≈ 34–35 h as a conflict. **Resolved 2026-11-13:** 200 h or more is confirmed; the smaller figures are parts of it | – |
| product-vision 2 – vision statement | "Keep LoDA ready for audit every day: Product Owners see a missing or failing proof while there is time to fix it, and auditors start from evidence that is already collected and checked." | (b) "Every policy duty, checked every day, with the proof on record." (c) "Turn the yearly audit scramble into a daily green board for every Product Owner." – (b) too abstract for users; (c) a slogan, not an outcome |
| product-vision 4 – goals | 4 goals (effort, early notice, global coverage, provable closure); traceability to demand / BP left out | A 5th goal for traceability – needs a process change outside QAC |
| to-be-journey 2 – step decisions | 14 to-be steps; no as-is step removed; Part B shown as "auditor uses the evidence", not a formal audit cycle | Model the formal audit stages from PRD B2 (procedure unknown, V-10) |
| story-map 3 – MVP line | GDPR, four POC-8 end-to-end rules, CSP, one pilot BP; skill, screenshots, other policies in Release 2 | Start with all 31 GDPR rules; or put the policy-to-rule skill in the MVP (DEC-16) |
| story-map 3 – daily run in MVP | S-20 in the MVP because DEC-14 decides it | Run on request only in the MVP |
| epics 2 – epic cut | 4 journey-segment epics, one per persona outcome | 3 epics (merge E-MVP-04 into E-MVP-03) |
| user-stories 2 – split | 1 spike + 4 stories for E-MVP-01; whole file rejected when one rule fails | Reject only the bad rule |

## 2. Where the skills fit QAC badly

1. **Shared journey, not one per persona.** The skills assume a persona walks through "their" scenario. In QAC each persona owns one section of a chain (rules → proof → audit). The templates handled this by adding a Persona column to the stages table, but `as-is-journey` and `to-be-journey` read as if there were one journey per persona ("Journey – P-01").
2. **Automated steps have no persona.** T-08 (the daily check) is done by the product. The to-be template wants a persona action per step; it was written as "QAC checks …" with P-01 able to start a run. The story map then hangs these cards on P-01.
3. **Two products in one.** Part A (continuous) and Part B (formal audit) have different rhythms. The pipeline has no place to say "this stage is a different product with its own release horizon"; Part B ended up as two steps whose MVP cards are partly manual.
4. **Unknowns that block a whole stage.** The formal audit procedure (V-10) is unknown. The skills handle unknown *values* with *(to be validated)* but not an unknown *stage*. Resolved by keeping T-13/T-14 thin and pushing the rest to "Later".
5. **Many open questions already exist.** The PRD has Q-, V-, DEP- and DEC- IDs. The skills create their own Open Questions lists; they were filled by pointing to the PRD IDs instead of inventing new ones. A rule in the skills for "reuse existing question IDs" would help.
6. **Product vision vs PRD.** The PRD already has goal, scope and decisions. `product-vision` produced a shorter version of the same; the new parts are the goals with metrics and the user-facing capability areas.
7. **No architecture stage.** QAC's hardest choices (CSP-only, on-prem model, OCR) are technical. The pipeline correctly keeps them out of the spine, but they shape the release plan (screenshots wait for DEP-12). The "Architecture Vision & NFRs" artifact listed as not covered in `agile-product-pipeline.md` §9 would have helped here.

## 3. Compared with QAC's existing plan

Existing plan: `qac-proposal-prd/analysis/roadmap/timeline-2026-11-12.md` and `stories-2026-11-12-4.md` (proposal, 12 Nov, not agreed).

| | Existing plan | This pipeline run |
|---|---|---|
| First epics | E-01 Rule registry (store + contract, dashboard, skill) → E-02 Daily CSP review (run, find, check, evidence log) | E-MVP-01 to E-MVP-04: rules live → proof checked → owner fixes gaps → auditor follows evidence, all on four rules |
| How epics are cut | By component / capability (registry, review, owner loop, coverage, formal audit) | By journey segment, each ending in a result one persona can see |
| Real data | Pilot on real CSP in M6, after M5 is complete (planned from 18 Dec) | Real proof for four rules is the MVP's learning goal |
| Owner loop (observations, fix / ignore) | M7 (Dec) | In the MVP |
| Policy-to-rule skill | In the first epic (F-03) | Release 2 – GDPR rules already exist |
| Screenshots, second policy | M7 | Release 2 |
| Formal audit (Part B) | M8 – full audit cycle, record, report | MVP: auditor reads evidence and closure history only; full cycle "Later" until V-10 is known |

**Main difference:** the existing plan builds the registry and the review fully before a Product Owner sees an observation or real proof is tried. The pipeline puts a thin version of every step in front of real users first. It is the same layer-vs-slice difference the DC run showed (`../dc-inception/epic-cut-comparison.html`).

**What the existing plan has that this run does not:** sizes, sprints, capacity, dependency dates and SOP checks (F-13). The pipeline does not estimate, by design.

## 4. Not done

- Stories for E-MVP-02 to E-MVP-04 (the DC run also stopped after the first epic).
- Nothing written to `qac-proposal-prd`; nothing committed.

## 5. Redo after the 12 Nov roadmap meeting (2026-11-16)

Backup of the first run: `v0.1/`. Source of the new input: `../qac-sources/qac-roadmap-2026-11-12.md`.

| Stage | Done | Choice made with the user |
|-------|------|---------------------------|
| discovery-users | `stakeholder-map.md`, `personas.md` → v0.2 | LoDA Manager (SH-12, P-04); two department leads (SH-04); QAC build team (SH-13); SH-06 DC team merged into SH-01; business owners not a row |
| as-is-journey (problem statement only) | `problem-statement.md` → v0.2 | Statement is example-free; examples in §1.1; DC process steps only for first scope; ranking of new themes is a default |
| product-vision | `product-vision.md` → v0.2 | Vision wording agreed; Part A (proactive, Jira events) and Part B (formal yearly audit) |

Open: `as-is-journey.md`, `to-be-journey.md`, `service-blueprint.md`, `story-map.md`, `release-plan.md`, `epics/` and `stories/` are still v0.1.
PRD decision DEC-13 (CSP only, pivots later) is treated as overturned *(to be validated with the PRD owner)*.
