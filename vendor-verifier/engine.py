import json
import os
import sys
from jsonschema import validate, ValidationError

def load_json(filepath):
    """Safely loads a JSON file from disk."""
    if not os.path.exists(filepath):
        print(f"[-] Error: Required file missing -> {filepath}")
        sys.exit(1)
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def run_verification():
    print("[*] Initializing Vendor Assurance Verification Engine...")
    
    # 1. Load inputs and schemas
    telemetry = load_json("vendor-telemetry.json")
    claims = load_json("vendor-claims.json")
    contract = load_json("assurance-and-contract.json")
    
    telemetry_schema = load_json("schemas/vendor-telemetry-schema.json")
    verdicts_schema = load_json("schemas/evidence-verdicts-schema.json")
    
    verdicts = []

    # 2. Validate Telemetry against Schema (Malformed input check)
    try:
        validate(instance=telemetry, schema=telemetry_schema)
        print("[+] Telemetry schema validation: PASSED")
    except ValidationError as e:
        print(f"[-] Telemetry schema validation FAILED: {e.message}")
        sys.exit(1)

    # 3. Check TLS Minimum Version (Passing vs Failing TLS)
    min_claimed = telemetry["tls"]["minimum_version_claimed"]
    for obs in telemetry["tls"]["observations"]:
        if obs["protocol"] < f"TLSv{min_claimed}":
            verdicts.append({
                "check_id": "tls.minimum",
                "status": "fail",
                "code": "TLS_BELOW_MINIMUM",
                "locator": f"vendor-telemetry.json#/tls/observations/[endpoint={obs['endpoint']}]",
                "reason": f"Observed protocol {obs['protocol']} is below claimed minimum {min_claimed}"
            })
        else:
            verdicts.append({
                "check_id": "tls.minimum",
                "status": "pass",
                "code": "TLS_COMPLIANT",
                "locator": f"vendor-telemetry.json#/tls/observations/[endpoint={obs['endpoint']}]",
                "reason": f"Observed protocol {obs['protocol']} meets requirements."
            })

    # 4. Check Privileged Access Hash Chain & Duplicates
    seen_events = set()
    expected_prev = "ROOT"
    
    for access in telemetry["privileged_access"]:
        ev_id = access["event_id"]
        
        # Check for duplicates (Malformed input / Duplicate event check)
        if ev_id in seen_events:
            verdicts.append({
                "check_id": "access.duplicate",
                "status": "malformed",
                "code": "DUPLICATE_EVENT_ID",
                "locator": f"vendor-telemetry.json#/privileged_access/[event_id={ev_id}]",
                "reason": f"Duplicate event ID detected: {ev_id}"
            })
        else:
            seen_events.add(ev_id)
            verdicts.append({
                "check_id": "access.duplicate",
                "status": "pass",
                "code": "UNIQUE_EVENT",
                "locator": f"vendor-telemetry.json#/privileged_access/[event_id={ev_id}]",
                "reason": f"Event ID {ev_id} is unique."
            })

        # Check Hash Chain Integrity (The planted cryptographic break)
        if access["previous_hash"] != expected_prev:
            verdicts.append({
                "check_id": "access.hash_chain",
                "status": "fail",
                "code": "HASH_CHAIN_BROKEN",
                "locator": f"vendor-telemetry.json#/privileged_access/[event_id={ev_id}]",
                "reason": f"Hash chain broken. Expected previous hash {expected_prev}, got {access['previous_hash']}"
            })
        else:
            verdicts.append({
                "check_id": "access.hash_chain",
                "status": "pass",
                "code": "HASH_CHAIN_VALID",
                "locator": f"vendor-telemetry.json#/privileged_access/[event_id={ev_id}]",
                "reason": "Hash chain sequence verified."
            })
        expected_prev = access["hash"]

    # 5. Check Deletion Jobs (Catching premature deletion success)
    for job in telemetry["deletion_jobs"]:
        job_id = job["job_id"]
        # If reported_at is after completed_at, that's time-travel / false reporting
        if job["reported_at"] > job["completed_at"]:
            verdicts.append({
                "check_id": "deletion.order",
                "status": "fail",
                "code": "SUCCESS_BEFORE_COMPLETION",
                "locator": f"vendor-telemetry.json#/deletion_jobs/[job_id={job_id}]",
                "reason": f"Job reported success at {job['reported_at']} before completion timestamp {job['completed_at']}"
            })
        else:
            verdicts.append({
                "check_id": "deletion.order",
                "status": "pass",
                "code": "DELETION_TIMELINE_VALID",
                "locator": f"vendor-telemetry.json#/deletion_jobs/[job_id={job_id}]",
                "reason": "Deletion timeline is logically consistent."
            })

        # Check backup purge proof (Insufficient vs Pass)
        if job["backup_purge_at"] is None:
            verdicts.append({
                "check_id": "deletion.backup",
                "status": "insufficient",
                "code": "BACKUP_PURGE_UNPROVEN",
                "locator": f"vendor-telemetry.json#/deletion_jobs/[job_id={job_id}]",
                "reason": "Backup purge timestamp is null; evidence is insufficient to verify purge completion."
            })

    # 6. Check Subprocessor Location Contradictions vs Claim LOC-02
    claimed_region = next((c["value"] for c in claims["claims"] if c["claim_id"] == "LOC-02"), "us-east-1")
    for sub in telemetry["subprocessors"]:
        if sub["region"] != claimed_region and sub["region"] != "United States":
            verdicts.append({
                "check_id": "location.claim",
                "status": "fail",
                "code": "REGION_CLAIM_CONTRADICTED",
                "locator": f"vendor-telemetry.json#/subprocessors/[id={sub['id']}]",
                "reason": f"Subprocessor {sub['name']} operates in {sub['region']}, contradicting exclusive region claim {claimed_region}"
            })

    # 7. Package and write the output report
    output_report = {
        "project": "GRC-A2",
        "marker": "UBI-A6-4AE4910C6E83",
        "verdicts": verdicts
    }

    # Validate our own output against verdicts schema
    try:
        validate(instance=output_report, schema=verdicts_schema)
    except ValidationError as e:
        print(f"[-] Critical Error: Output report violates verdict schema: {e.message}")
        sys.exit(1)

    with open("evidence-verdicts.json", "w", encoding="utf-8") as f:
        json.dump(output_report, f, indent=2)
    
    print("[+] Verification complete. Report generated at: evidence-verdicts.json")

if __name__ == "__main__":
    run_verification()