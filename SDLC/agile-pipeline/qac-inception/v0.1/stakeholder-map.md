# QAC – Stakeholder Map

> Status: Draft | Version 0.1 | 2026-11-13. *(to be validated)* = assumption, not yet confirmed. Source shorthand: see `../qac-sources/qac-context.md`.

## 1. Stakeholders

| ID | Stakeholder group | Role | Interest in the initiative | Influence | Interest | Quadrant | Persona? | Source |
|----|-------------------|------|----------------------------|-----------|----------|----------|----------|--------|
| SH-01 | Product Owners / artifact owners (CSP, Saperion, DIP) | Primary user | Know which proof is missing before the audit; stop filling audit sheets by hand | Low | High | Keep informed | Yes – P-01 | Bidurin; MoM 15 Oct; PRD §5 |
| SH-02 | QC auditors (internal) | Primary user | Verify evidence that is already collected; see closure without a full re-audit | Low | High | Keep informed | Yes – P-02 | Amina; MoM 15 Oct |
| SH-03 | Control designers / rule authors (LoDA team, policy owner, audit SME) | Primary user | Turn policies into checkable rules once, and change them without code | High | High | Manage closely | Yes – P-03 | BC §3; PRD §3A, DEC-01 |
| SH-04 | Department lead (decisions and escalations) | Sponsor, decision-maker | Less audit effort (200 h or more today); scope decisions; process changes such as a shared demand ID | High | High | Manage closely | No | Notes; MoM 14 Oct; PRD §8 |
| SH-05 | QAC Product Owner | Decision-maker | Requirements, scope and backlog of QAC | High | High | Manage closely | No – owns the backlog, not a user | BC §3 |
| SH-06 | DC team (Demand & Consulting) | Affected party, supplier | Produces demand-level artifacts (BRD); asked for Jira signals in the later phase | Low | Low | Monitor | No | BC §1, §5.5; PRD DEP-09 |
| SH-07 | Technical lead and infrastructure | Supplier | CSP and Jira access, hosting, on-prem model, OCR capability | High | Low | Keep satisfied | No | PRD §8 DEP-05–DEP-07, DEP-12 |
| SH-08 | External auditors, Corporate Audit, GIS / BISO reviewers | Secondary user *(to be validated, V-11)* | A formal record they can re-check | High | Low | Keep satisfied | No – role in Part B unknown (V-10, V-11) | PRD B1, Q-B4 |
| SH-09 | CDP / LCO and Legal | Approver, supplier of policy texts *(to be validated, V-16)* | Correct reading of data-protection duties; provide A 17.4 | High | Low | Keep satisfied | No | VL V-09, V-16 |
| SH-10 | Business Partners (BPs, as data controllers) | Affected party | Their right to audit LoDA as processor (GDPR Art 28(3)(h)) | Low | Low | Monitor | No – not QAC users | PRD A1h rule 31, Q-B4 |
| SH-11 | Cross-stream roadmap owner | Affected party | QAC milestones fit the LoDA roadmap | Low | Low | Monitor | No | BC §3 |

Excluded: the old external audit team (2021–22) – historical only (MoM 15 Oct). The internal audit (IA) team – "no internal audit team to ask" (PRD DEC-10).

## 2. Influence / Interest Grid

| | Low interest | High interest |
|---|---|---|
| **High influence** | Keep satisfied: SH-07, SH-08, SH-09 | Manage closely: SH-03, SH-04, SH-05 |
| **Low influence** | Monitor: SH-06, SH-10, SH-11 | Keep informed: SH-01, SH-02 |

## 3. Open Questions

1. Are POs and control designers one group or two? Since v12 POs generate rules with the policy-to-rule skill (PRD DEC-16), while the LoDA team reviews them (DEC-01). Kept as two groups because their tasks differ. *(assumed – to be validated)*
2. Who runs the formal audit: internal QC, external, or both (V-11)? SH-02 is mapped as the internal QC auditor; SH-08 as the possible external one. *(assumed – to be validated)*
3. Does any group outside LoDA (CDP / LCO) approve rules before they go live (Q-A32)? Default: no, the LoDA team reviews. *(assumed – to be validated)*
