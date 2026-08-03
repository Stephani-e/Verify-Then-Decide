redlines_content = """# Data Processing Agreement (DPA) & Contract Redline Schedule
**Vendor:** PeopleFlow (Vendor Assessment UBI-2026-0158)  
**Document Purpose:** Mandatory contractual amendments required prior to procurement sign-off to address empirical audit contradictions and telemetry exceptions.

---

## Section 1: Identity & Access Management SLA (Ref: `IAM-04` / `CON-001`)

### Existing Contract / Vendor Claim
> *Vendor Claim IAM-04:* "Access is removed within 24 hours after termination."

### Empirical Audit Finding
* SOC 2 Type II Exception (CC6.2): 4 out of 25 sampled terminated accounts remained enabled for 6 to 19 days post-termination.

### Mandatory DPA Redline Amendment
> **Clause 4.2 (Personnel Deprovisioning & Access Revocation):**  
> Vendor shall revoke all system, application, and network access for terminated personnel within **twenty-four (24) hours** of termination notification. Vendor shall integrate automated Human Resources Information System (HRIS) triggers to enforce deprovisioning.  
> 
> **SLA Penalty Metric:** Any deprovisioning delay exceeding 24 hours shall result in a **5% service credit** of the monthly invoicing fee per incident. Delays exceeding 72 hours shall constitute a material breach of this Agreement.

---

## Section 2: Logging, Alerting & Audit Log Retention (Ref: `LOG-07` / `CON-002`)

### Existing Contract / Vendor Claim
> *Vendor Claim LOG-07:* "Security alerts are reviewed daily and retained for 1 year."

### Empirical Audit Finding
* SOC 2 Type II Exception (CC7.2): Alert review evidence was missing for 7 out of 40 sampled days.

### Mandatory DPA Redline Amendment
> **Clause 7.1 (Security Monitoring & Event Logging):**  
> Vendor shall maintain automated Security Information and Event Management (SIEM) logging and alerting. Alert review workflows must be auditable and backed by immutable system logs. Audit logs must be retained for a minimum of **one (1) year** in hot/cool storage.  
> 
> **Verification Requirement:** Vendor shall provide Customer with a quarterly SOC 2 bridge letter and summary attestation verifying daily alert review compliance.

---

## Section 3: Data Residency & Subprocessor Governance (Ref: `LOC-02` / `CON-003`)

### Existing Contract / Vendor Claim
> *Vendor Claim LOC-02:* "us-east-1 exclusive US data hosting."

### Empirical Audit Finding
* Telemetry Export Exception: Subprocessor telemetry indicates offshore data operations in the Philippines (`SUB-HELP`, Tier-1 Support) and the Netherlands (`SUB-MAIL`, Transactional Email).

### Mandatory DPA Redline Amendment
> **Clause 9.3 (Data Residency & Subprocessor Restrictions):**  
> Customer PII and HR records shall be hosted exclusively within the United States (`us-east-1`). Any transfer of data or administrative access to offshore subprocessors (including HelpSphere Services Ltd and MailRelay BV) requires:  
> 1. Execution of valid Standard Contractual Clauses (SCCs).  
> 2. Mandatory data masking/anonymization for Tier-1 support ticket attachments.  
> 3. Thirty (30) days prior written notice and explicit opt-in consent from Customer before onboarding new subprocessors.

---

## Section 4: Deletion Windows & Backup Snapshot Purging (Ref: `DEL-05` / `CON-004`)

### Existing Contract / Vendor Claim
> *Vendor Claim DEL-05:* "Customer data is promptly deleted after termination."

### Empirical Audit Finding
* Contractual DPA Gap: Standard DPA terms permit a 180-day deletion window.  
* Telemetry Export Exception: Deletion job DEL-711 reported success before its actual completion timestamp (timeline violation) and completed with a null backup purge (backup_purge_status: null).

### Mandatory DPA Redline Amendment
> **Clause 11.4 (Data Erasure & Backup Termination):**  
> Upon contract termination or formal deletion request, Vendor shall purge all Customer data from production environments within **thirty (30) days** (reducing the standard 180-day window).  
> 
> **Backup Purging Enforcement:** All encrypted backup snapshots containing Customer data must be permanently overwritten or cryptographically destroyed within **sixty (60) days**. Vendor shall issue a formal Certificate of Deletion confirming both production and backup erasure.

---

## Section 5: Cryptographic Protocols in Transit (Ref: `ENC-03`)

### Existing Contract / Vendor Claim
> *Vendor Claim ENC-03:* "Data is encrypted in transit and at rest."

### Empirical Audit Finding
* Telemetry Export Exception: Endpoint `files.peopleflow.invalid` actively accepts deprecated **TLSv1.0** connections on port 443.

### Mandatory DPA Redline Amendment
> **Clause 6.2 (Transport Layer Security Minimums):**  
> Vendor shall disable all legacy cryptographic protocols across all public and internal endpoints. Transport Layer Security **TLS 1.2 or TLS 1.3** shall be strictly enforced. Any endpoint accepting TLSv1.0 or TLSv1.1 shall be classified as a Priority 1 security defect requiring remediation within 14 business days.

---

## Section 6: Privileged Access & Audit Log Integrity (Ref: Security Defect `DEF-01`)

### Existing Contract / Vendor Claim
> *No explicit claim made in vendor documentation. Standards require verifiable non-repudiation and forensic integrity for audit logs.*

### Empirical Audit Finding
* Telemetry Export Exception: Privileged access logs show evidence of tampering or system failure. Event `PA-002` was duplicated, and the cryptographic hash chain broke at event `PA-003` (returned `WRONG` instead of the expected previous hash).

### Mandatory DPA Redline Amendment
> **Clause 7.2 (Audit Log Immutability & Cryptographic Integrity):**  
> Vendor shall ensure all privileged access logs are immutable, sequentially linked via a cryptographic hash chain, and free of duplicated event identifiers. Any evidence of log tampering or broken hash chains shall constitute a material security breach requiring immediate disclosure and forensic remediation.
"""

with open("contract-redlines.md", "w", encoding="utf-8") as f:
    f.write(redlines_content.strip())

print("Saved contract-redlines.md successfully!")