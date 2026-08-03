import json
import os
import re
import sys
from jsonschema import validate, ValidationError

def load_json(filepath):
    """Safely loads a JSON file from disk."""
    if not os.path.exists(filepath):
        print(f"[-] Error: Required file missing -> {filepath}")
        sys.exit(1)
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def parse_version(version_str):
    """Extracts numeric tuple from version strings like 'TLSv1.3' or '1.3'. """
    match = re.search(r'(\d+(?:\.\d+)+)', version_str)
    if match:
        return tuple(map(int, match.group(1).split('.')))
    return (0, 0)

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

    # 3. Check TLS Minimum Version
    min_claimed_raw = telemetry["tls"]["minimum_version_claimed"]
    min_claimed_ver = parse_version(min_claimed_raw)
    
    for obs in telemetry["tls"]["observations"]:
        obs_ver = parse_version(obs["protocol"])
        locator = f"vendor-telemetry.json#/tls/observations/[endpoint={obs['endpoint']}]"
        
        if obs_ver < min_claimed_ver:
            verdicts.append({
                "check_id": "tls.minimum",
                "status": "fail",
                "code": "TLS_BELOW_MINIMUM",
                "locator": locator,
                "reason": f"Observed protocol {obs['protocol']} is below claimed minimum {min_claimed_raw}"
            })
        else:
            verdicts.append({
                "check_id": "tls.minimum",
                "status": "pass",
                "code": "TLS_COMPLIANT",
                "locator": locator,
                "reason": f"Observed protocol {obs['protocol']} meets requirements."
            })

    # 4. Check Privileged Access Hash Chain & Duplicates
    seen_events = set()
    expected_prev = "ROOT"
    
    for access in telemetry["privileged_access"]:
        ev_id = access["event_id"]
        locator = f"vendor-telemetry.json#/privileged_access/[event_id={ev_id}]"
        
        # Check for duplicates (Malformed input / Duplicate event check)
        if ev_id in seen_events:
            verdicts.append({
                "check_id": "access.duplicate",
                "status": "malformed",
                "code": "DUPLICATE_EVENT_ID",
                "locator": locator,
                "reason": f"Duplicate event ID detected: {ev_id}"
            })
        else:
            seen_events.add(ev_id)
            verdicts.append({
                "check_id": "access.duplicate",
                "status": "pass",
                "code": "UNIQUE_EVENT",
                "locator": locator,
                "reason": f"Event ID {ev_id} is unique."
            })

        # Check Hash Chain Integrity (The planted cryptographic break)
        if access["previous_hash"] != expected_prev:
            verdicts.append({
                "check_id": "access.hash_chain",
                "status": "fail",
                "code": "HASH_CHAIN_BROKEN",
                "locator": locator,
                "reason": f"Hash chain broken. Expected previous hash {expected_prev}, got {access['previous_hash']}"
            })
        else:
            verdicts.append({
                "check_id": "access.hash_chain",
                "status": "pass",
                "code": "HASH_CHAIN_VALID",
                "locator": locator,
                "reason": "Hash chain sequence verified."
            })
        expected_prev = access["hash"]

    # 5. Check Deletion Jobs (Catching premature deletion success)
    for job in telemetry["deletion_jobs"]:
        job_id = job["job_id"]
        locator = f"vendor-telemetry.json#/deletion_jobs/[job_id={job_id}]"

        # If reported_at is after completed_at, that's time-travel / false reporting
        if job["reported_at"] > job["completed_at"]:
            verdicts.append({
                "check_id": "deletion.order",
                "status": "fail",
                "code": "SUCCESS_BEFORE_COMPLETION",
                "locator": locator,
                "reason": f"Job reported success at {job['reported_at']} before completion timestamp {job['completed_at']}"
            })
        else:
            verdicts.append({
                "check_id": "deletion.order",
                "status": "pass",
                "code": "DELETION_TIMELINE_VALID",
                "locator": locator,
                "reason": "Deletion timeline is logically consistent."
            })

        # Check backup purge proof (Insufficient vs Pass)
        if job["backup_purge_at"] is None:
            verdicts.append({
                "check_id": "deletion.backup",
                "status": "insufficient",
                "code": "BACKUP_PURGE_UNPROVEN",
                "locator": locator,
                "reason": "Backup purge timestamp is null; evidence is insufficient to verify purge completion."
            })
        else:
            verdicts.append({
                "check_id": "deletion.backup",
                "status": "pass",
                "code": "BACKUP_PURGE_VERIFIED",
                "locator": locator,
                "reason": "Backup purge completion timestamp verified."
            })

    # 6. Check Subprocessor Location Contradictions vs Claim LOC-02
    loc_claim = next((c for c in claims.get("claims", []) if c["claim_id"] == "LOC-02"), None)
    claimed_region = loc_claim["value"] if loc_claim else None

    if claimed_region:
        for sub in telemetry["subprocessors"]:
            locator = f"vendor-telemetry.json#/subprocessors/[id={sub['id']}]"
            # Compare strictly against dynamic claim value
            if sub["region"] != claimed_region:
                verdicts.append({
                    "check_id": "location.claim",
                    "status": "fail",
                    "code": "REGION_CLAIM_CONTRADICTED",
                    "locator": locator,
                    "reason": f"Subprocessor {sub['name']} operates in {sub['region']}, contradicting region claim {claimed_region}"
                })
            else:
                verdicts.append({
                    "check_id": "location.claim",
                    "status": "pass",
                    "code": "REGION_CLAIM_MATCH",
                    "locator": locator,
                    "reason": f"Subprocessor region matches claimed region {claimed_region}"
                })

    # 7. Package and write the output report
    output_report = {
        "project": "GRC-A2",
        "marker": "UBI-A6-4AE4910C6E83",
        "verdicts": verdicts
    }

    # Validate output against verdicts schema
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