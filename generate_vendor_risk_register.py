import pandas as pd

# Define complete vendor risk register dataset
risk_register_data = [
    {
        "risk_id": "RSK-001",
        "category": "Identity & Access Management",
        "risk_description": (
            "Delayed deprovisioning of terminated personnel accounts (up to 19"
            " days active post-termination)."
        ),
        "source_reference": "CON-001 (SOC 2 CC6.2)",
        "inherent_likelihood": "High",
        "inherent_impact": "High",
        "inherent_risk_score": "Critical",
        "mitigation_control": (
            "Mandatory DPA Clause 4.2 requiring 24-hr deprovisioning SLA,"
            " automated HRIS synchronization, and financial fee penalties."
        ),
        "residual_likelihood": "Low",
        "residual_impact": "Medium",
        "residual_risk_score": "Low",
        "status": "Pending DPA Sign-off",
    },
    {
        "risk_id": "RSK-002",
        "category": "Security Monitoring & Auditing",
        "risk_description": (
            "Inconsistent alert monitoring and missing audit evidence for 7 of"
            " 40 days sampled."
        ),
        "source_reference": "CON-002 (SOC 2 CC7.2)",
        "inherent_likelihood": "Medium",
        "inherent_impact": "High",
        "inherent_risk_score": "High",
        "mitigation_control": (
            "Mandatory DPA Clause 7.1 requiring automated SIEM logging,"
            " immutable log storage, and quarterly bridge letter submissions."
        ),
        "residual_likelihood": "Low",
        "residual_impact": "Low",
        "residual_risk_score": "Low",
        "status": "Post-Launch Monitoring Plan",
    },
    {
        "risk_id": "RSK-003",
        "category": "Data Sovereignty & Privacy",
        "risk_description": (
            "Undisclosed offshore PII processing in the Philippines (HelpSphere)"
            " and Netherlands (MailRelay) contradicting US-only claim."
        ),
        "source_reference": "CON-003 (SUB-HELP, SUB-MAIL)",
        "inherent_likelihood": "High",
        "inherent_impact": "High",
        "inherent_risk_score": "High",
        "mitigation_control": (
            "Mandatory DPA Clause 9.3 requiring Standard Contractual Clauses"
            " (SCCs), support ticket PII masking, and explicit opt-in consent."
        ),
        "residual_likelihood": "Low",
        "residual_impact": "Medium",
        "residual_risk_score": "Medium",
        "status": "Pending DPA Sign-off",
    },
    {
        "risk_id": "RSK-004",
        "category": "Data Lifecycle & Deletion",
        "risk_description": (
            "Excessive 180-day contract deletion window and unverified backup"
            " snapshot purging (job DEL-711 null purge)."
        ),
        "source_reference": "CON-004 (DEL-711)",
        "inherent_likelihood": "High",
        "inherent_impact": "Medium",
        "inherent_risk_score": "High",
        "mitigation_control": (
            "Mandatory DPA Clause 11.4 shortening deletion window to 30 days"
            " and requiring cryptographic backup deletion certificates within"
            " 60 days."
        ),
        "residual_likelihood": "Low",
        "residual_impact": "Low",
        "residual_risk_score": "Low",
        "status": "Pending DPA Sign-off",
    },
    {
        "risk_id": "RSK-005",
        "category": "Cryptography & Transit Security",
        "risk_description": (
            "File storage endpoint (files.peopleflow.invalid) accepts"
            " deprecated TLSv1.0 protocol on port 443."
        ),
        "source_reference": "ENC-03 (Telemetry Export)",
        "inherent_likelihood": "Medium",
        "inherent_impact": "Medium",
        "inherent_risk_score": "Medium",
        "mitigation_control": (
            "Mandatory DPA Clause 6.2 requiring deprecation of TLS 1.0/1.1 and"
            " enforcement of TLS 1.2+ minimum within 14 business days."
        ),
        "residual_likelihood": "Low",
        "residual_impact": "Low",
        "residual_risk_score": "Low",
        "status": "Remediation Verification Required",
    },
    {
        "risk_id": "RSK-006",
        "category": "Log Integrity & Cryptographic Auditing",
        "risk_description": (
            "Empirical log integrity failure with duplicate access event PA-002"
            " and a broken cryptographic hash chain at event PA-003."
        ),
        "source_reference": "CON-005 (Empirical Log Analysis)",
        "inherent_likelihood": "Medium",
        "inherent_impact": "High",
        "inherent_risk_score": "High",
        "mitigation_control": (
            "Mandatory DPA Clause 7.3 requiring verifiable cryptographic hash"
            " chains for access logs and contractual breach penalties for"
            " evidence tampering."
        ),
        "residual_likelihood": "Low",
        "residual_impact": "Low",
        "residual_risk_score": "Low",
        "status": "Pending DPA Sign-off",
    },
]

# Convert dataset to DataFrame and save CSV file
df_risk = pd.DataFrame(risk_register_data)
df_risk.to_csv("vendor-risk-register.csv", index=False)
print("Saved vendor-risk-register.csv successfully!")