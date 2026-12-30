# Testing

## Reported local test runs

The following commands were run on the developer's Windows environment and reported as passing:

```powershell
python -m pytest tests/test_biobert.py -v
# 7 passed

python -m pytest tests/test_reporting.py -v
# 24 passed

python -m pytest tests/test_backend.py -v
# 48 passed
```

**Reported total: 79 passed** across the three test suites.

These results describe the reported local runs. They do not establish that tests have been rerun in GitHub Actions or in a clean environment from this repository commit. The latest Phase 2 source archive will be added and reviewed before publishing reproducible setup and CI instructions.

## What the tests do and do not establish

Passing automated tests can verify expected software behavior for the covered fixtures and assertions. They do not prove:
- diagnostic accuracy or clinical validity;
- robustness across hospitals, scanners, populations or documentation styles;
- safe interpretation of negation, temporality or family history outside tested cases;
- regulatory compliance or readiness for clinical deployment.

## Re-running after source upload

From the project root, activate the project's virtual environment and install dependencies using the dependency file included in the verified source snapshot. Then run:

```powershell
python -m pytest tests/test_biobert.py -v
python -m pytest tests/test_reporting.py -v
python -m pytest tests/test_backend.py -v
```

If the actual test paths or dependency instructions differ in the uploaded source, update this document to match the repository rather than creating placeholder commands.
