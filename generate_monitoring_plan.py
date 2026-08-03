monitoring_plan_yaml = """# PeopleFlow Post-Launch Monitoring & Governance Plan
# Assessment Reference: UBI-2026-0158
# Purpose: Operational oversight schedule to verify ongoing compliance with DPA redlines and mitigate identified audit exceptions.

metadata:
  vendor_name: "PeopleFlow"
  assessment_id: "UBI-2026-0158"
  effective_date: "2026-08-01"
  review_cycle: "Quarterly"
  owner: "Enterprise Security & Compliance Team"

monitoring_schedule:
  - control_id: "MON-IAM-01"
    related_claim: "IAM-04"
    related_risk: "RSK-001"
    title: "HRIS Deprovisioning & IAM SLA Verification"
    frequency: "Monthly"
    owner: "Identity & Access Management (IAM) Operations"
    description: >
      Monitor automated HRIS-to-IAM synchronization logs in-order to verify that terminated personnel accounts are deprovisioned within the mandatory 24-hour SLA.
    verification_method: "Automated API sampling of termination tickets against directory active status."
    escalation_trigger: "Any account remaining active >24 hours post-termination trigger."

  - control_id: "MON-LOG-01"
    related_claim: "LOG-07"
    related_risk: "RSK-002"
    title: "SIEM Alert Review & Log Retention Audit"
    frequency: "Quarterly"
    owner: "Security Operations Center (SOC)"
    description: >
      Verify that security alerts are reviewed daily without gaps and confirm that audit logs are retained in storage for at least 365 days.
    verification_method: "Review quarterly SOC 2 Type II bridge letters and sample SIEM audit trail evidence."
    escalation_trigger: "Missing daily review evidence or log retention drops below 365 days."

  - control_id: "MON-LOC-01"
    related_claim: "LOC-02"
    related_risk: "RSK-003"
    title: "Data Residency & Subprocessor Governance Review"
    frequency: "Semi-Annually"
    owner: "Privacy & Vendor Risk Management"
    description: >
      Audit subprocessor telemetry and ticket attachments to ensure PII remains in us-east-1 and that offshore support access (HelpSphere / MailRelay) enforces PII masking and SCC compliance.
    verification_method: "Inspect subprocessor inventory reports and sample tier-1 support ticket attachments for unmasked PII."
    escalation_trigger: "Detection of unmasked PII offshore or unauthorized subprocessor onboarding without 30-day notice."

  - control_id: "MON-DEL-01"
    related_claim: "DEL-05"
    related_risk: "RSK-004"
    title: "Data Erasure & Backup Purge Verification"
    frequency: "Quarterly"
    owner: "Data Governance & Privacy Officer"
    description: >
      Verify that production data deletion requests are completed within the 30-day DPA window and that backup snapshots are purged within 60 days.
    verification_method: "Collect and cryptographically verify signed Certificates of Deletion and backup purge logs."
    escalation_trigger: "Null backup purge completion timestamps or deletion jobs exceeding 30 days."

  - control_id: "MON-ENC-01"
    related_claim: "ENC-03"
    related_risk: "RSK-005"
    title: "Transport Layer Security (TLS) Endpoint Vulnerability Scanning"
    frequency: "Continuous / Bi-Weekly"
    owner: "Infrastructure Security & Vulnerability Management"
    description: >
      Scan public and internal endpoints (including files.peopleflow.invalid) to ensure TLS 1.0/1.1 remain disabled and TLS 1.2+ is strictly enforced.
    verification_method: "Automated external TLS cipher suite scanning and SSL/TLS configuration benchmarks."
    escalation_trigger: "Any endpoint negotiation accepting TLSv1.0 or TLSv1.1 protocols."

  - control_id: "MON-ACC-01"
    related_claim: "N/A (Implied Integrity)"
    related_risk: "RSK-006"
    title: "Privileged Access Log Integrity Verification"
    frequency: "Weekly"
    owner: "Security Operations Center (SOC)"
    description: >
      Verify that all privileged access logs maintain an unbroken cryptographic hash chain sequence and contain no duplicated event IDs.
    verification_method: "Automated hash sequence validation script executed against exported telemetry access logs."
    escalation_trigger: "Detection of any broken hash chain links or duplicate event IDs in access logs."
"""

with open("monitoring-plan.yaml", "w", encoding="utf-8") as f:
    f.write(monitoring_plan_yaml.strip())

print("Saved monitoring-plan.yaml successfully!")