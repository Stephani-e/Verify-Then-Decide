import pandas as pd

# Define the complete 11-column contradiction matrix dataset
contradictions_data = [
    {
        "id": "CON-001",
        "artifact_a": "vendor-claims.json",
        "locator_a": "claims/[claim_id=IAM-04]",
        "claim_a": (
            "Access is removed within 24 hours after termination (IAM-04)."
        ),
        "artifact_b": "assurance-and-contract.json",
        "locator_b": "soc2/exceptions/[control=CC6.2]",
        "contrary_fact": (
            "4 of 25 terminated accounts remained enabled for up to 6 to 19 days"
            " post-termination (SOC 2 CC6.2)."
        ),
        "evidence_quality": "High (Independent Type II SOC 2 Audit Finding)",
        "risk_consequence": (
            "Allowing former personnel to retain active system access for up to"
            " 19 days after termination will create critical unauthorized access"
            " and risk data extraction."
        ),
        "follow_up": (
            "The vendor is required to implement automated HRIS-tied"
            " deprovisioning and submit evidence of IAM reconciliation daily."
        ),
        "decision_effect": (
            "Mandatory DPA redline that will enforce a 24-hour SLA with"
            " financial penalties for deprovisioning delays."
        ),
    },
    {
        "id": "CON-002",
        "artifact_a": "vendor-claims.json",
        "locator_a": "claims/[claim_id=LOG-07]",
        "claim_a": (
            "Security alerts are reviewed daily and retained for 1 year"
            " (LOG-07)."
        ),
        "artifact_b": "assurance-and-contract.json",
        "locator_b": "soc2/exceptions/[control=CC7.2]",
        "contrary_fact": (
            "For 7 of 40 sampled days the alert-review evidence was missing"
            " (SOC 2 CC7.2)."
        ),
        "evidence_quality": "High (Independent Type II SOC 2 Audit Finding)",
        "risk_consequence": (
            "If the alert monitoring is inconsistent it will create blind spots"
            " where security incidents or lateral movements could go undetected."
        ),
        "follow_up": (
            "Request the root-cause analysis for missing audit evidence and"
            " verification of automated SIEM alert logging implementation."
        ),
        "decision_effect": (
            "A quarterly SOC 2 bridge letter and SIEM audit log retention"
            " checks should be added to the post-launch plan for monitoring."
        ),
    },
    {
        "id": "CON-003",
        "artifact_a": "vendor-claims.json",
        "locator_a": "claims/[claim_id=LOC-02]",
        "claim_a": "us-east-1 exclusive US data hosting (LOC-02).",
        "artifact_b": "vendor-telemetry.json",
        "locator_b": "subprocessors/[id=SUB-HELP]",
        "contrary_fact": (
            "HelpSphere carries out operations in the Philippines (support/ticket"
            " attachments) & MailRelay in the Netherlands (SUB-HELP, SUB-MAIL)."
        ),
        "evidence_quality": "High (Verified Technical Telemetry Export)",
        "risk_consequence": (
            "The HR and PII data is exposed to offshore subprocessors without"
            " proper regional data residency controls or an explicit"
            " disclosure."
        ),
        "follow_up": (
            "The vendor is required to provide Standard Contractual Clauses"
            " (SCCs) and restrict offshore support access to anonymized data."
        ),
        "decision_effect": (
            "Redline DPA to govern international data transfers and require"
            " clear opt-in consent for offshore subprocessors."
        ),
    },
    {
        "id": "CON-004",
        "artifact_a": "vendor-claims.json",
        "locator_a": "claims/[claim_id=DEL-05]",
        "claim_a": (
            "Customer data is promptly deleted after termination (DEL-05)."
        ),
        "artifact_b": "assurance-and-contract.json",
        "locator_b": "dpa/deletion_window_days",
        "contrary_fact": (
            "DPA allows 180 days for deletion; telemetry deletion job DEL-711 reported"
            " success at 14:00:00Z prior to its completion at 12:00:00Z (timeline inversion)"
            " and returned a null backup purge."
        ),
        "evidence_quality": "High (Contractual DPA terms & Telemetry Deletion Log)",
        "risk_consequence": (
            "If customer HR data persists in production for 6 months and in"
            " backups indefinitely this violates data minimization and GDPR"
            " retention principles."
        ),
        "follow_up": (
            "Cryptographic proof of backup purging and reduction of the"
            " standard deletion window must be provided."
        ),
        "decision_effect": (
            "Redline DPA to mandate a 30-day deletion window maximum and"
            " verifiable certificates for the backup purge."
        ),
    },
]

# Convert dictionary list to a DataFrame and write out the sanitized CSV file
df_matrix = pd.DataFrame(contradictions_data)
df_matrix.to_csv("contradiction-matrix.csv", index=False)
print("Saved contradiction-matrix.csv successfully!")