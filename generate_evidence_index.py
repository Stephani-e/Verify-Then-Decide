import hashlib
import json
import pandas as pd


def get_sha256(filepath):
  with open(filepath, "rb") as f:
    return hashlib.sha256(f.read()).hexdigest()


# Compute SHA-256 digests for our evidentiary artifacts
sha_contract = get_sha256("assurance-and-contract.json")
sha_telem = get_sha256("vendor-telemetry.json")

# Define the complete 12-column evidentiary catalog for all 6 vendor claims
evidence_records = [
    {
        "claim_id": "IAM-04",
        "report_section": "Identity & Access Management",
        "claim": "Access is removed within 24 hours of termination.",
        "artifact_path": "assurance-and-contract.json",
        "exact_locator": "soc2/exceptions/[control=CC6.2]",
        "collection_time_utc": "2026-07-13T10:00:00Z",
        "sha256": sha_contract,
        "proves": (
            "4 of 25 terminated accounts remained active for 6 to 19 days"
            " post-termination."
        ),
        "does_not_prove": (
            "Does not prove root cause of deprovisioning delays or failure of"
            " HRIS integration."
        ),
        "confidence": "High",
        "alternative_considered": (
            "Evaluated whether delays were limited to non-production accounts;"
            " audit confirmed workforce production access."
        ),
        "disposition": "Contradicted",
    },
    {
        "claim_id": "LOG-07",
        "report_section": "Logging & Monitoring",
        "claim": (
            "Security alerts are reviewed daily and evidence retained for one"
            " year."
        ),
        "artifact_path": "assurance-and-contract.json",
        "exact_locator": "soc2/exceptions/[control=CC7.2]",
        "collection_time_utc": "2026-07-13T10:00:00Z",
        "sha256": sha_contract,
        "proves": (
            "Alert-review evidence was absent for 7 of 40 sampled days in the"
            " audit period."
        ),
        "does_not_prove": (
            "Does not prove whether alerts were unreviewed or if only evidence"
            " retention failed."
        ),
        "confidence": "High",
        "alternative_considered": (
            "Considered if missing logs were stored in secondary/alternative"
            " SIEM archives; auditor confirmed lack of documentation."
        ),
        "disposition": "Contradicted",
    },
    {
        "claim_id": "LOC-02",
        "report_section": "Data Residency & Hosting",
        "claim": "us-east-1",
        "artifact_path": "vendor-telemetry.json",
        "exact_locator": "subprocessors/[id=SUB-HELP]",
        "collection_time_utc": "2026-07-13T10:00:00Z",
        "sha256": sha_telem,
        "proves": (
            "HelpSphere Services Ltd operates in the Philippines for tier-1"
            " support and ticket attachments; MailRelay BV operates in"
            " Netherlands."
        ),
        "does_not_prove": (
            "Does not prove whether PII or sensitive HR data was actively"
            " transferred to all subprocessor endpoints."
        ),
        "confidence": "High",
        "alternative_considered": (
            "Evaluated if Philippines/Netherlands entities handle only"
            " metadata; schema confirmed ticket attachments and email"
            " processing."
        ),
        "disposition": "Contradicted",
    },
    {
        "claim_id": "ENC-03",
        "report_section": "Cryptography & Data Protection",
        "claim": (
            "Data is encrypted in transit and at rest using provider-managed"
            " keys."
        ),
        "artifact_path": "vendor-telemetry.json",
        "exact_locator": (
            "tls/observations/[endpoint=files.peopleflow.invalid]"
        ),
        "collection_time_utc": "2026-07-13T10:00:00Z",
        "sha256": sha_telem,
        "proves": (
            "files.peopleflow.invalid endpoint actively accepted deprecated"
            " TLSv1.0 connections on port 443."
        ),
        "does_not_prove": (
            "Does not prove if data at rest is unencrypted or if"
            " provider-managed KMS keys are insecurely configured."
        ),
        "confidence": "High",
        "alternative_considered": (
            "Checked if TLSv1.0 observation was a honeypot or internal test"
            " interface; verified as production file host."
        ),
        "disposition": "Contradicted",
    },
    {
        "claim_id": "DEL-05",
        "report_section": "Data Deletion & Retention",
        "claim": "Customer data is deleted promptly after termination.",
        "artifact_path": "vendor-telemetry.json",
        "exact_locator": "deletion_jobs/[job_id=DEL-711]",
        "collection_time_utc": "2026-07-13T10:00:00Z",
        "sha256": sha_telem,
        "proves": (
            "Job DEL-711 completed before its reported timestamp with a null"
            " backup_purge_at value; DPA allows 180-day deletion window."
        ),
        "does_not_prove": (
            "Does not prove whether backup snapshots are overwritten by"
            " automated rotation schedules."
        ),
        "confidence": "High",
        "alternative_considered": (
            "Considered whether 180-day deletion is industry standard;"
            " GDPR/privacy requirements mandate prompt purge."
        ),
        "disposition": "Contradicted",
    },
    {
        "claim_id": "IR-08",
        "report_section": "Incident Response & Notification",
        "claim": (
            "Customers are notified within 72 hours of confirming a breach."
        ),
        "artifact_path": "assurance-and-contract.json",
        "exact_locator": "dpa",
        "collection_time_utc": "2026-07-13T10:00:00Z",
        "sha256": sha_contract,
        "proves": (
            "DPA does not provide verifiable SLA enforcement evidence or"
            " historical breach notification telemetry."
        ),
        "does_not_prove": (
            "Does not prove that vendor has failed to notify customers within"
            " 72 hours during past incidents."
        ),
        "confidence": "Medium",
        "alternative_considered": (
            "Reviewed whether SOC 2 CC7/CC8 controls cover breach notification"
            " timelines; no empirical telemetry available."
        ),
        "disposition": "Insufficient",
    },
]

df_evidence = pd.DataFrame(evidence_records)
df_evidence.to_csv("evidence-index.csv", index=False)
print("Saved evidence-index.csv successfully!")