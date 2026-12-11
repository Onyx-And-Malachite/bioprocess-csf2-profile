# Downstream Purification Pharmaceuticals Process and CSF 2.0 NIST Cybersecurity GRC Framework

**A NIST Cybersecurity Framework 2.0 Current vs. Target Profile for a GMP downstream pharmaceutical purification suite, with a compliance-as-code gap scoring tool.**

[![CSF 2.0 Gap Report](https://github.com/Onyx-And-Malachite/Downstream-Purification-Pharmaceuticals-Process-and-CSF-2.0-NIST-Cybersecurity-GRC-Framework/actions/workflows/report.yml/badge.svg)](https://github.com/Onyx-And-Malachite/Downstream-Purification-Pharmaceuticals-Process-and-CSF-2.0-NIST-Cybersecurity-GRC-Framework/actions/workflows/report.yml)

![Current vs Target](reports/gap-chart.png)

## Why this project
Downstream purification (chromatography, viral inactivation, UF/DF) is where a high-value biologic batch becomes drug substance. These skids are often run by **Windows PCs and PLCs that sit outside normal IT security**, with shared logins, unsupported operating systems, and always-on vendor access. In this setting, a cyber incident isn't just an IT problem. It's a **batch loss, data integrity, and patient safety problem**.

This repo applies **NIST CSF 2.0** to that environment and connects cybersecurity controls to GMP expectations (21 CFR Part 11, EU Annex 11, ALCOA+).

## What's inside
| Path | Contents |
|---|---|
| [`docs/01-environment.md`](docs/01-environment.md) | Fictional site, unit operations, systems, and data flow diagram |
| [`profile/csf2-profile.yaml`](profile/csf2-profile.yaml) | 30 CSF 2.0 subcategories across all 6 functions, each with current and target maturity, evidence, owner, and gap |
| [`risk-register/risks.csv`](risk-register/risks.csv) | 12 bioprocess-specific risk scenarios mapped to CSF subcategories |
| [`tools/gap_report.py`](tools/gap_report.py) | Validates the data and generates the gap report and chart |
| [`reports/gap-report.md`](reports/gap-report.md) | Generated output: function summary, top 10 priority gaps, ranked risks |
| [`docs/02-roadmap.md`](docs/02-roadmap.md) | 30/60/90-day remediation roadmap |
| [`docs/03-policy-access-control.md`](docs/03-policy-access-control.md) | Access control policy for GMP computerized systems |
| [`docs/04-incident-playbook.md`](docs/04-incident-playbook.md) | Playbook for ransomware during a chromatography run, including the QA batch disposition decision |
| [`.github/workflows/report.yml`](.github/workflows/report.yml) | CI pipeline that validates and regenerates the report on every push |

## Key findings (fictional)
- **Biggest gap: Recover.** No tested backups, gold images, or post-recovery verification before returning a skid to GMP use.
- **Top priority: audit trail review (DE.CM-03).** It is linked to 4 risks, including data manipulation and unauthorized method edits.
- **Structural root cause:** a flat network (PR.IR-01) and shared operator logins (PR.AA-01).

See the full [gap report](reports/gap-report.md).

## How it works
```mermaid
flowchart LR
    A[csf2-profile.yaml] --> T[gap_report.py]
    B[risks.csv] --> T
    S[profile.schema.json] --> T
    T -->|validate| C{Valid?}
    C -->|no| F[CI fails]
    C -->|yes| R[gap-report.md + gap-chart.png]
```
- **Validation:** schema check, valid CSF ID format, target ≥ current, no duplicates, and every risk's CSF reference must exist in the profile.
- **Scoring:** priority = (target − current) × (linked risks + 1), so gaps that drive multiple risks rank first.
- **CSF IDs verified:** all 30 subcategory IDs were checked against the official [NIST CSF 2.0 Core (CSWP 29)](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf).
- **Maturity scale (project convention):** 1 Ad hoc · 2 Partial · 3 Implemented and documented · 4 Measured and improving. CSF 2.0 Tiers describe organization-wide rigor; this per-subcategory scale is a common practitioner approach.

## Try it yourself (no install needed)
Change one number in your browser and watch the results change. Each edit triggers the GitHub Actions workflow, which reruns the analysis and posts the results on the run page.

**How to run a demo**
1. Open the file named in the demo below and click the **pencil icon** (Edit).
2. Make the change, then click **Commit changes**. If this isn't your repo, GitHub will create a fork and open a pull request. That works too.
3. Go to the **Actions** tab (or the **Checks** tab on your pull request), open the newest run, and scroll to **CSF 2.0 Gap Report: Results**.
4. Compare the results with the baseline in [`reports/gap-report.md`](reports/gap-report.md).

| # | Scenario | File | Change | What you'll see |
|---|---|---|---|---|
| 1 | **A control improves:** QA starts reviewing audit trails | [`profile/csf2-profile.yaml`](profile/csf2-profile.yaml) | Under `id: DE.CM-03`, change `current: 2` → `current: 4` | DE.CM-03 drops off the #1 priority spot, PR.IR-01 (network segmentation) becomes #1, and the Detect gap shrinks from 2.00 to 1.50 |
| 2 | **A risk becomes less likely:** offline backups are in place | [`risk-register/risks.csv`](risk-register/risks.csv) | On the `R-02` row, change likelihood `3` → `1` | Ransomware risk score falls from 15 to 5, its rating goes from High to Low, and it drops out of the top 5 risks |
| 3 | **Leadership raises the bar** | [`profile/csf2-profile.yaml`](profile/csf2-profile.yaml) | Under `id: RS.MA-02`, change `target: 3` → `target: 4` | The Respond gap grows and the overall target rises |
| 4 | **Bad data is caught** | [`risk-register/risks.csv`](risk-register/risks.csv) | On the `R-10` row, change `RC.RP-05` → `RC.RP-99` | The run fails with a red X and the message `R-10 references RC.RP-99, which is not in the profile`. No report is produced from bad input |

**The logic behind the changes**
- Risk score = likelihood × impact (each 1–5). Ratings: 20+ Critical, 15+ High, 8+ Medium, below 8 Low.
- Gap priority = (target − current) × (number of linked risks + 1), so gaps that drive several risks rank first.
- Validation runs before scoring: valid CSF ID format, scores 1–4, target ≥ current, no duplicates, and every risk must point to a subcategory that exists in the profile.

> **Tip:** to run a demo without changing the baseline, make your edit on a new branch (GitHub offers this when you commit) and open a pull request. The results appear on the pull request, and `main` stays unchanged.

## Run it locally
```bash
git clone https://github.com/Onyx-And-Malachite/Downstream-Purification-Pharmaceuticals-Process-and-CSF-2.0-NIST-Cybersecurity-GRC-Framework.git
cd Downstream-Purification-Pharmaceuticals-Process-and-CSF-2.0-NIST-Cybersecurity-GRC-Framework
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python tools/gap_report.py           # validate and generate the report
python tools/gap_report.py --check   # validate only
```
To run a "what if" scenario, change a `current` score in the YAML, rerun the tool, and watch the priorities shift.

## Skills demonstrated
- NIST CSF 2.0 Organizational Profiles (Govern, Identify, Protect, Detect, Respond, Recover)
- OT/ICS security concepts (segmentation, vendor access, ISA/IEC 62443 zones)
- GMP data integrity (Part 11, Annex 11, ALCOA+) and change control
- Risk assessment, policy writing, and incident response planning
- Python, YAML/JSON Schema, Git, and GitHub Actions (compliance as code)

## References
- [NIST Cybersecurity Framework 2.0 (CSWP 29)](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- [NIST CSF 2.0 Reference Tool](https://csrc.nist.gov/Projects/Cybersecurity-Framework/Filters#/csf/filters)
- [21 CFR Part 11](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-11)
- [FDA Guidance: Data Integrity and Compliance with Drug CGMP](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers)
- [NIST SP 800-82 Rev. 3: Guide to OT Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final)

## Disclaimer
All organizations, systems, scores, and findings are **fictional** and were created for educational and portfolio purposes. No proprietary or employer information is included.

## Roadmap for this repo
- [ ] Add a NIST AI RMF profile for an ML model that predicts chromatography column performance
- [ ] Add an Azure / Entra ID Conditional Access design for MES users
- [ ] Export the report to HTML via GitHub Pages
