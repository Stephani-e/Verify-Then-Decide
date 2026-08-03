# Vendor Risk Decision & Verification Engine

---

## Project Architecture

```text
├── schemas/
│   ├── vendor-telemetry-schema.json   # JSON schema validating vendor telemetry data structures
│   └── evidence-verdicts-schema.json  # JSON schema governing structured engine verification verdicts
├── tests/
│   └── test_engine.py           # Pytest suite enforcing verification rules
├── vendor-verifier/
│   └── engine.py                # Automated telemetry & compliance validation engine
├── assessment-manifest.json
├── assurance-and-contract.json  # Ingested SOC 2 exceptions & DPA terms
├── continuity-record.md         # Operational continuity and disaster recovery record
├── contract-redlines.md         # Negotiated contract amendments and DPA redlines
├── contradiction-matrix.csv     # Matrix mapping empirical evidence contradictions
├── data-flow.graphml            # GraphML architectural data flow diagram
├── evidence-index.csv           # Comprehensive index of audit evidence items
├── evidence-verdicts.json       # Generated structured output verdicts
├── integrity-attestation.md     # Signed integrity statement
├── monitoring-plan.yaml         # Continuous compliance and security monitoring plan
├── README.md                    # This reproduction guide
├── vendor-claims.json           # Ingested vendor SIG claims
├── vendor-risk-memo.pdf         # Ingested vendor SIG claims
├── vendor-risk-register.csv     # Comprehensive vendor risk register and scoring table
└── vendor-telemetry.json  # Ingested technical telemetry & security observations
```

## Getting Started

### Exact Reproduction Order
1. Install required dependencies:
   ```cmd
   pip install jsonschema pytest reportlab


## Running Tests & Compiling Bundles

### 1. Run the verification engine to process raw inputs and generate the verdicts report:
```cmd
python vendor-verifier/engine.py
```

### 2. Run the automated test suite to verify pipeline integrity:

```cmd
python -m pytest
```