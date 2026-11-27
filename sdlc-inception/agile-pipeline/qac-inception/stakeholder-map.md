# QAC – Stakeholder Map

> Status: Draft | Version 0.2 | 2026-11-16. Redone after the 12 Nov roadmap meeting; v0.1 is in `v0.1/`. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`; **MoM 12 Nov** = `../qac-sources/qac-roadmap-2026-11-12.md`. For the DC roles in detail see `../dc-inception/stakeholder-map.md`.

## 1. Stakeholders

| ID | Stakeholder group | Role | Interest in the initiative | Influence | Interest | Quadrant | Persona? | Source |
|----|-------------------|------|----------------------------|-----------|----------|----------|----------|--------|
| SH-12 | LoDA Manager (Balaji) | Highest-level stakeholder; sponsor, decision-maker, user of the status view | See, without Excel, email or many discussions, whether the processes and policies are followed and what is missing; shorter internal audit; process adherence and GDPR equally important | High | High | Manage closely | Yes – P-04 | User input; MoM 12 Nov 19:50, 57:17, 1:03:01 |
| SH-04 | Department leads (two leads under the LoDA Manager) | Sponsor, decision-maker | Less audit effort (200 h or more today); scope decisions; process changes such as a shared demand ID | High | High | Manage closely | No – covered by P-04 *(to be validated)* | User input; Notes; MoM 14 Oct; PRD §8 |
| SH-05 | QAC Product Owner | Decision-maker | Requirements, scope and backlog of QAC | High | High | Manage closely | No – owns the backlog, not a user | BC §3 |
| SH-13 | QAC build team | Supplier; shapes approach, scope and timeline | Builds QAC; wants real work before a framework, a realistic scope and a stated timeline | High | High | Manage closely | No – builders, not users | User input; MoM 12 Nov 14:11, 1:04:19 |
| SH-03 | Control designers / rule authors (LoDA team, policy owner, audit SME) | Primary user | Turn policies into checkable rules once, and change them without code | High | High | Manage closely | Yes – P-03 | BC §3; PRD §3A, DEC-01 |
| SH-01 | Product Owners, stream leads and artifact owners – one group per process team or use case | Primary user | Know which proof and process steps are missing before the audit; create and keep their own proof; stop filling audit sheets by hand. DC is the first use case: the demand manager is the PO and the demand owner is the artifact owner *(to be validated)* | Low | High | Keep informed | Yes – P-01 | User input; Bidurin; MoM 15 Oct; PRD §5; MoM 12 Nov 42:43 |
| SH-02 | QC auditors (internal) | Primary user | Verify evidence that is already collected; see closure without a full re-audit | Low | High | Keep informed | Yes – P-02 | Amina; MoM 15 Oct |
| SH-07 | Technical lead and infrastructure | Supplier | CSP and Jira access, hosting, on-prem model, OCR capability | High | Low | Keep satisfied | No | PRD §8 DEP-05–DEP-07, DEP-12 |
| SH-08 | External auditors, Corporate Audit, GIS / BISO reviewers | Secondary user *(to be validated, V-11)* | A formal record they can re-check | High | Low | Keep satisfied | No – role in Part B unknown (V-10, V-11) | PRD B1, Q-B4 |
| SH-09 | CDP / LCO and Legal | Approver, supplier of policy texts *(to be validated, V-16)* | Correct reading of data-protection duties; provide A 17.4 | High | Low | Keep satisfied | No | VL V-09, V-16 |
| SH-10 | Business Partners (BPs, as data controllers) | Affected party | Their right to audit LoDA as processor (GDPR Art 28(3)(h)) | Low | Low | Monitor | No – not QAC users | PRD A1h rule 31, Q-B4 |
| SH-11 | Cross-stream roadmap owner | Affected party | QAC milestones fit the LoDA roadmap | Low | Low | Monitor | No | BC §3 |

**Merged:** SH-06 "DC team" is now part of SH-01. DC is a process and the first use case for QAC; its people (demand manager, demand owner) are product owners and artifact owners like those of any other process team. *(User input, 2026-11-16)*

Excluded: the old external audit team (2021–22) – historical only (MoM 15 Oct). The internal audit (IA) team – "no internal audit team to ask" (PRD DEC-10). Business owners who confirm user lists and role matrices – not a stakeholder row; see open question 5.

## 2. Influence / Interest Grid

| | Low interest | High interest |
|---|---|---|
| **High influence** | Keep satisfied: SH-07, SH-08, SH-09 | Manage closely: SH-03, SH-04, SH-05, SH-12, SH-13 |
| **Low influence** | Monitor: SH-10, SH-11 | Keep informed: SH-01, SH-02 |

## 3. Open Questions

1. Are POs and control designers one group or two? Since v12 POs generate rules with the policy-to-rule skill (PRD DEC-16), while the LoDA team reviews them (DEC-01). Kept as two groups because their tasks differ. *(assumed – to be validated)*
2. Who runs the formal audit: internal QC, external, or both (V-11)? SH-02 is mapped as the internal QC auditor; SH-08 as the possible external one. *(assumed – to be validated)*
3. Does any group outside LoDA (CDP / LCO) approve rules before they go live (Q-A32)? Default: no, the LoDA team reviews. *(assumed – to be validated)*
4. The DC transcript calls Balaji the demand manager (`../dc-sources/meeting-transcript-12-11-2026.md`, line 1231); here the demand manager is the PO in SH-01. Default: for QAC the demand manager is a PO; Balaji acts as LoDA Manager. *(assumed – to be validated)*
5. Who confirms user lists and role matrices ("the business"), and does QAC need to record that confirmation? Default: not a stakeholder row until the first duty of this kind is in scope. *(assumed – to be validated)*
6. Are the stream leads in SH-01 different people from the two department leads in SH-04? Default: different; stream leads own proof, department leads decide scope. *(assumed – to be validated)*
7. Is the Amina in the DC transcript (demand owner) the same person as the Amina in the QAC audit notes (QC auditor)? Not checked. *(to be validated)*
