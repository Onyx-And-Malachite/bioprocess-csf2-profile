# 02 — Remediation Roadmap (30 / 60 / 90 days and beyond)

Priorities come from [`reports/gap-report.md`](../reports/gap-report.md). Every change to a validated system goes through **GMP change control** with QA impact assessment.

## Days 0–30: Quick wins and ownership
| Action | CSF refs | Owner | Done when |
|---|---|---|---|
| Publish OT security RACI (IT / Automation / MFG / QA) | GV.RR-02 | Site Director | Signed RACI |
| Disable always-on vendor access; require ticket + approval | GV.SC-07, DE.CM-06 | Automation | Access off by default |
| Start OT asset inventory (OS, software, firmware, IP) | ID.AM-01, ID.AM-02 | Automation | 100% of skids listed |
| Back up all chromatography methods and skid configs | PR.DS-11 | IT Infra | First backup verified |
| Approve GMP access control policy | GV.PO-01, PR.AA-01 | CISO + QA | Policy effective |

## Days 31–60: Identity and visibility
| Action | CSF refs | Owner | Done when |
|---|---|---|---|
| Replace shared HMI logins with named accounts | PR.AA-01, PR.AA-05 | Automation / IAM | Zero shared accounts |
| MFA on vendor + privileged access via broker | PR.AA-03 | IAM | MFA enforced |
| Periodic audit trail review SOP | DE.CM-03 | QA | SOP effective, first review done |
| Forward skid OS and app logs to SIEM | PR.PS-04, DE.AE-02 | SOC | Logs visible in SIEM |
| Draw and approve data flow diagram | ID.AM-03 | OT Network | Diagram under document control |

## Days 61–90: Response and recovery
| Action | CSF refs | Owner | Done when |
|---|---|---|---|
| Approve OT incident playbook (docs/04) | RS.MA-01, RS.MA-02 | CSIRT + QA | Tabletop exercise completed |
| Build gold images for skid PCs | RC.RP-01 | Automation | Images stored offline |
| Test-restore one skid under protocol | RC.RP-03, RC.RP-05 | Validation | Protocol executed and approved |

## 3–12 months: Structural fixes
- **Network segmentation** into zones and conduits (ISA/IEC 62443 approach) with a historian DMZ (PR.IR-01, RS.MI-01).
- **Passive OT network monitoring** (DE.CM-01).
- **Lifecycle plan** for unsupported skid PCs with vendor-qualified upgrades (PR.PS-02).
- Re-run `tools/gap_report.py` quarterly and track progress against the target profile.
