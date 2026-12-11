# CSF 2.0 Gap Report

**Organization:** Contoso BioPharma (fictional)  
**Scope:** Building 4 Downstream Purification Suite — chromatography, UF/DF, buffer prep, historian, MES interface  
**Generated:** 2026-12-11 by `tools/gap_report.py`

![Current vs Target](gap-chart.png)

## Summary by function

| Function | Subcategories | Avg current | Avg target | Gap |
|---|---|---|---|---|
| Govern (GV) | 5 | 1.80 | 3.40 | **1.60** |
| Identify (ID) | 5 | 1.60 | 3.60 | **2.00** |
| Protect (PR) | 10 | 1.80 | 3.80 | **2.00** |
| Detect (DE) | 4 | 1.25 | 3.25 | **2.00** |
| Respond (RS) | 3 | 1.33 | 3.00 | **1.67** |
| Recover (RC) | 3 | 1.00 | 3.33 | **2.33** |

## Top 10 priority gaps

Priority = (target - current) x (linked risks + 1).

| Rank | ID | Current → Target | Linked risks | Owner | Gap to close |
|---|---|---|---|---|---|
| 1 | DE.CM-03 | 2 → 4 | 4 | QA | Risk-based periodic audit trail review procedure |
| 2 | PR.IR-01 | 1 → 4 | 2 | OT Network | Segment OT per ISA/IEC 62443 zones & conduits; DMZ for historian |
| 3 | PR.AA-01 | 1 → 4 | 1 | Automation / IAM | Unique named accounts; AD/Entra-integrated where supported |
| 4 | RC.RP-05 | 1 → 4 | 1 | Validation / QA | Pre-approved post-recovery verification (IQ/OQ subset) before GMP use |
| 5 | PR.AA-05 | 2 → 4 | 2 | QA / Automation | Role-based access: Operator, Supervisor, Method Admin, QA Reviewer |
| 6 | PR.DS-11 | 2 → 4 | 2 | IT Infrastructure | Immutable backups of skid images + methods; annual restore test |
| 7 | PR.PS-04 | 2 → 4 | 2 | Automation / SOC | Forward OS + application logs to central SIEM |
| 8 | GV.RR-02 | 1 → 3 | 1 | Site IT / OT Engineering | RACI for OT assets across IT, Automation, MFG, QA |
| 9 | GV.SC-07 | 1 → 3 | 1 | Procurement / Automation | Vendor security questionnaire + remote access requirements in contracts |
| 10 | ID.AM-02 | 2 → 4 | 1 | Automation Engineering | Track software versions and support status per skid |

## Risk register (ranked)

| ID | Asset | Scenario | L | I | Score | Rating | CSF refs |
|---|---|---|---|---|---|---|---|
| R-01 | Chromatography HMI | Shared operator login prevents attribution of actions | 5 | 4 | 20 | Critical | PR.AA-01, PR.AA-05, DE.CM-03 |
| R-04 | Skid control PC | Unpatched/unsupported OS exploited | 4 | 4 | 16 | High | PR.PS-02, ID.RA-01, ID.AM-02 |
| R-02 | Skid control PC | Ransomware encrypts skid PC during a purification run | 3 | 5 | 15 | High | PR.IR-01, PR.DS-11, RS.MI-01, RC.RP-01 |
| R-03 | Vendor remote access | Compromised vendor credentials used to access skid | 3 | 5 | 15 | High | GV.SC-07, PR.AA-03, DE.CM-06 |
| R-08 | OT network | Malware spreads from corporate IT to flat OT network | 3 | 5 | 15 | High | PR.IR-01, DE.CM-01, ID.AM-03 |
| R-06 | Chromatography method files | Unauthorized method edit (gradient / flow / pooling criteria) | 3 | 4 | 12 | Medium | PR.AA-05, PR.PS-01, DE.CM-03 |
| R-07 | Audit trails | Audit trail disabled or not reviewed | 3 | 4 | 12 | Medium | PR.PS-04, DE.CM-03, GV.OC-03 |
| R-09 | Backups | Backups missing or corrupt when needed | 3 | 4 | 12 | Medium | PR.DS-11, RC.RP-03 |
| R-12 | Roles and ownership | No clear owner for OT security tasks | 4 | 3 | 12 | Medium | GV.RR-02, GV.PO-01, RS.MA-01 |
| R-05 | Historian | Process data altered or deleted | 2 | 5 | 10 | Medium | PR.DS-01, PR.PS-04, DE.CM-03 |
| R-10 | Recovered systems | Restored skid used without verifying integrity | 2 | 5 | 10 | Medium | RC.RP-05, PR.PS-01 |
| R-11 | USB / removable media | Infected USB used to transfer reports | 3 | 3 | 9 | Medium | PR.PS-01, DE.AE-02, PR.AT-01 |

_Fictional data for portfolio purposes. Not an assessment of any real organization._
