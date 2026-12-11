# 01 — Environment Description (Fictional)

> All names, systems, and findings are fictional and created for portfolio purposes.

## Business context
Contoso BioPharma's Building 4 purifies a monoclonal antibody (mAb) drug substance. A single 2,000 L batch represents weeks of upstream cell culture. A cyber event during downstream processing can mean lost product, a supply interruption, and regulatory exposure, so **cyber risk here equals product quality and patient safety risk**.

## Process steps in scope
| Step | Unit operation | Key data |
|---|---|---|
| 1 | Protein A capture chromatography | UV280, pressure, conductivity, elution pool volume |
| 2 | Low-pH viral inactivation | pH, hold time, temperature |
| 3 | Cation / anion exchange polishing | Gradient, fraction pooling criteria |
| 4 | Viral filtration | Differential pressure, throughput |
| 5 | UF/DF (concentration + buffer exchange) | TMP, flux, diavolumes, final concentration |
| 6 | Buffer preparation | Recipe, conductivity, pH |

## Systems in scope
| System | Role | GMP relevance |
|---|---|---|
| Chromatography skids (x3) + control PCs | Execute methods, store run results | Part 11 electronic records |
| UF/DF skid + HMI | TFF control | Part 11 electronic records |
| PLCs | Real-time control | Process control |
| Process historian | Long-term time-series data | Batch record support |
| MES / eBR | Electronic batch records | Release decision |
| LIMS | In-process and release testing | QC data |
| Active Directory / Entra ID | Identity | Access control |
| Vendor remote access gateway | Skid vendor support | Third-party risk |

## Data flow
```mermaid
flowchart LR
    subgraph OT["OT Zone — Purification Suite"]
        C1[Chrom Skid 1<br/>PC + PLC]
        C2[Chrom Skid 2<br/>PC + PLC]
        UF[UF/DF Skid<br/>HMI + PLC]
        BP[Buffer Prep]
    end
    subgraph DMZ["OT DMZ (target state)"]
        H[(Process Historian)]
        JH[Jump Host / Remote Access Broker]
    end
    subgraph IT["Enterprise IT"]
        MES[MES / eBR]
        LIMS[LIMS]
        AD[AD / Entra ID]
        SIEM[SIEM / SOC]
    end
    V[Skid Vendor]

    C1 --> H
    C2 --> H
    UF --> H
    BP --> H
    H --> MES
    LIMS --> MES
    MES --> QA[QA Batch Review & Release]
    V -. MFA + recorded session .-> JH
    JH -. just-in-time .-> C1
    AD --> MES
    H -. logs .-> SIEM
```

## Current-state observations (summary)
- Skids sit on a **flat network** shared with office PCs.
- Operators use a **shared login** on HMIs.
- Skid PCs run an **unsupported OS**; patches are deferred because of the effort to revalidate.
- Vendors have **always-on remote access** with no MFA or session recording.
- Methods and run results are **not backed up**; no restore has ever been tested.
- There is no OT-specific incident response or recovery procedure.

These observations drive the scores in [`profile/csf2-profile.yaml`](../profile/csf2-profile.yaml) and the scenarios in [`risk-register/risks.csv`](../risk-register/risks.csv).
