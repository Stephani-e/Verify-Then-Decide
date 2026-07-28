# Vendor Risk Decision & Verification Engine

---

## Project Architecture

```text
├── vendor-verifier/
│   └── engine.py                # Automated telemetry & compliance validation engine
├── schemas/
│   ├── vendor-telemetry-schema.json
│   └── evidence-verdicts-schema.json
├── tests/
│   └── test_engine.py           # Pytest suite enforcing verification rules
├── vendor-claims.json           # Ingested vendor SIG claims
├── assurance-and-contract.json  # Ingested SOC 2 exceptions & DPA terms
├── vendor-telemetry.json        # Ingested technical telemetry & security observations
├── evidence-verdicts.json       # Generated structured output verdicts
├── README.md                    # This reproduction guide
└── integrity-attestation.md     # Signed integrity statement
```

## Getting Started

### Exact Reproduction Order
1. Install required dependencies:
   ```cmd
   pip install jsonschema pytest


## Running Tests & Compiling Bundles

### 1. Run the verification engine to process raw inputs and generate the verdicts report:
```cmd
python vendor-verifier/engine.py
```

### 2. Run the automated test suite to verify pipeline integrity:

```cmd
python -m pytestpytest
```
