import os
import json
import pytest
from jsonschema import validate

def test_input_files_exist():
    assert os.path.exists("vendor-claims.json"), "vendor-claims.json is missing"
    assert os.path.exists("assurance-and-contract.json"), "assurance-and-contract.json is missing"
    assert os.path.exists("vendor-telemetry.json"), "vendor-telemetry.json is missing"

def test_schemas_exist():
    assert os.path.exists("schemas/vendor-telemetry-schema.json"), "Telemetry schema missing"
    assert os.path.exists("schemas/evidence-verdicts-schema.json"), "Verdicts schema missing"

def test_telemetry_schema_validity():
    with open("vendor-telemetry.json", "r", encoding="utf-8") as f:
        telemetry = json.load(f)
    with open("schemas/vendor-telemetry-schema.json", "r", encoding="utf-8") as f:
        schema = json.load(f)
    validate(instance=telemetry, schema=schema)

def test_output_verdicts_schema_validity():
    assert os.path.exists("evidence-verdicts.json"), "evidence-verdicts.json must be generated first by running engine.py"
    with open("evidence-verdicts.json", "r", encoding="utf-8") as f:
        report = json.load(f)
    with open("schemas/evidence-verdicts-schema.json", "r", encoding="utf-8") as f:
        schema = json.load(f)
    validate(instance=report, schema=schema)
    
    # Assert marker and project structure
    assert report["marker"] == "UBI-A6-4AE4910C6E83"
    assert report["project"] == "GRC-A2"
    assert len(report["verdicts"]) > 0

def test_verdicts_statuses_restricted():
    with open("evidence-verdicts.json", "r", encoding="utf-8") as f:
        report = json.load(f)
    allowed_statuses = {"pass", "fail", "insufficient", "malformed"}
    for v in report["verdicts"]:
        assert v["status"] in allowed_statuses, f"Invalid verdict status: {v['status']}"