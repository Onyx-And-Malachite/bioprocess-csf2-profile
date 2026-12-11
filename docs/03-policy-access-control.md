# 03 — Policy: Access Control for GMP Computerized Systems

| Field | Value |
|---|---|
| Policy ID | POL-OT-001 (fictional) |
| Applies to | All GMP computerized systems in the Downstream Purification Suite |
| Owner | CISO, co-approved by Head of Quality |
| CSF 2.0 refs | GV.PO-01, PR.AA-01, PR.AA-03, PR.AA-05, DE.CM-03 |
| Regulatory drivers | 21 CFR Part 11, EU GMP Annex 11, ALCOA+ |

## 1. Purpose
Make sure every action on a GMP system can be attributed to one person, that access is limited to what each role needs, and that access is reviewed regularly.

## 2. Requirements
1. **Unique accounts.** Shared or generic accounts are prohibited for any action that creates, modifies, or approves GMP data. Service accounts must have no interactive login.
2. **Role-based access.** Each system defines the following roles at minimum:
   | Role | Can | Cannot |
   |---|---|---|
   | Operator | Run approved methods, record observations | Edit methods, delete data, change audit trail settings |
   | Supervisor | Operator rights + acknowledge alarms, approve run start | Edit methods |
   | Method Administrator | Create and edit methods in a draft state | Approve own methods, run GMP batches |
   | QA Reviewer | Review data and audit trails, approve methods | Run or edit methods |
   | System Administrator | Manage users and configuration | Generate or approve GMP data |
3. **Separation of duties.** No individual may both author and approve the same method or record.
4. **Authentication.** Passwords meet corporate standards. MFA is required for remote access, vendor access, and system administrator accounts.
5. **Vendor access.** Disabled by default. Enabled per ticket, time-limited, brokered through the jump host, and recorded.
6. **Joiner / mover / leaver.** Access is granted only through an approved request and removed within 24 hours of a role change or departure.
7. **Access review.** System owners review user lists and roles **quarterly**. QA verifies the review.
8. **Audit trails.** Audit trails must stay enabled and must not be editable by users. Review frequency is risk-based and defined per system.

## 3. Exceptions
Where a legacy system cannot support unique accounts, the system owner documents a **risk-assessed exception** with compensating controls (for example, a paper logbook, physical access control, or a supervisor witness) and a remediation date. Exceptions expire after 12 months.

## 4. Compliance
Violations are handled through the deviation and CAPA process and HR policy as appropriate.
