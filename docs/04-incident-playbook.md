# 04 — Incident Playbook: Ransomware During a Chromatography Run

| Field | Value |
|---|---|
| Playbook ID | PB-OT-003 (fictional) |
| CSF 2.0 refs | RS.MA-01, RS.MA-02, RS.MI-01, RC.RP-01, RC.RP-03, RC.RP-05 |
| Roles | Shift Supervisor, Automation Engineer, CSIRT Lead, QA On-call, MFG Manager |

## Scenario
During a Protein A capture step, the control PC on Chromatography Skid 2 shows a ransom note. The PLC is still running the loaded method, but the HMI and run data are unavailable.

## Guiding principle
**Product safety first, then containment, then evidence.** The PLC may finish the step safely even if the PC is lost. Don't power off equipment without the Automation Engineer.

## Phase 1: Detect and triage (0–15 min)
- [ ] Operator notifies Shift Supervisor. Supervisor calls CSIRT and QA On-call.
- [ ] Confirm the process state: is the PLC still running? What step and volume is it on? Are there any alarms?
- [ ] Record times, observations, and photos of screens in the batch record and an incident log. **This is GMP data.**
- [ ] Assign GMP severity:
  | Severity | Criteria |
  |---|---|
  | SEV-1 | Product in process at risk OR data integrity of a released or in-process batch in question |
  | SEV-2 | GMP system affected, no product in process |
  | SEV-3 | Non-GMP system affected |

## Phase 2: Contain (15–60 min)
- [ ] Disconnect the **network** of the affected skid PC (pull the cable or disable the switch port). **Do not power it off**, because that preserves memory for forensics.
- [ ] Isolate other skids from the corporate network if segmentation allows (RS.MI-01).
- [ ] Suspend vendor remote access for the whole suite.
- [ ] Automation decides whether the PLC can safely complete the current step or hold.

## Phase 3: Batch disposition decision (QA-led)
| Question | If yes | If no |
|---|---|---|
| Did the step complete within validated parameters, shown by independent data (PLC, historian, paper records)? | Continue under deviation; QA assesses | Hold the product pool; open an investigation |
| Can the full electronic record be reconstructed? | Attach reconstruction to the deviation | Document the data gap; QA assesses impact on release |
| Could the attacker have altered methods or setpoints? | Treat the batch as suspect until proven otherwise | Document the rationale |

The final disposition belongs to **QA**, not IT or Manufacturing.

## Phase 4: Eradicate and recover
- [ ] CSIRT collects forensic images, identifies the entry point, and resets credentials.
- [ ] Rebuild the PC from a **verified gold image** (check the hash before use, RC.RP-03).
- [ ] Restore methods from backup and compare them against the approved versions.
- [ ] Run the **pre-approved post-recovery verification** (IQ/OQ subset) before GMP use (RC.RP-05).
- [ ] QA releases the system for GMP use in writing.

## Phase 5: Post-incident
- [ ] Hold a lessons-learned meeting within 10 business days.
- [ ] Open a CAPA for the root cause and update the risk register and CSF profile scores.
- [ ] Evaluate regulatory or customer notification obligations with Legal and Regulatory Affairs.
