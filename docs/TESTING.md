# Testing

This document records test commands and results reported by the developer. It distinguishes local test execution from CI or clinical validation.

## Phase 2 — reported local test runs

Run the following commands from `2_Phase2_Multimodal_App/` after installing its development dependencies:

```powershell
pip install -r requirements-dev.txt

python -m pytest tests/test_biobert.py -v
# 7 passed

python -m pytest tests/test_reporting.py -v
# 24 passed

python -m pytest tests/test_backend.py -v
# 48 passed
```

**Reported total: 79 passed** across these three suites in the developer's local Windows environment.

These results are reported local runs. They do not establish that GitHub Actions ran successfully, that the tests were reproduced in a clean environment, or that the application is clinically valid. Some integration paths require model checkpoints and sample data. The real BioBERT checkpoint is downloaded lazily when clinical context is first analysed; adapter tests may use a controlled test pipeline.

## Full Phase 2 test suite

From `2_Phase2_Multimodal_App/`:

```powershell
pip install -r requirements-dev.txt
python -m pytest
```

The full suite may include tests that need optional local data or real model weights. Review test markers and fixture requirements before interpreting skipped or unavailable integration checks.

## Phase 1

Phase 1 has its own test suite and CI workflow. Run from `1_Phase1_Lung_CT_App/`:

```powershell
pip install -r requirements-dev.txt --extra-index-url https://download.pytorch.org/whl/cpu
python -m pytest
```

The Phase 1 README and [Phase 1 testing guide](../1_Phase1_Lung_CT_App/docs/TESTING.md) describe weight-dependent tests, lint, frontend checks and the expected results for that subproject. Do not combine Phase 1 and Phase 2 test counts.

## What passing tests establish

Automated tests can check expected software behavior for the fixtures and assertions they cover. They do not establish:
- diagnostic accuracy or clinical validity;
- robustness across hospitals, scanners, populations or documentation styles;
- correct interpretation of negation, temporality or family-history attribution beyond tested cases;
- regulatory compliance, safety certification or readiness for clinical deployment.

## Reporting future results

When adding test results, include:
1. Exact command and working directory.
2. Python and relevant dependency versions.
3. Whether model weights, network access, GPU or datasets were required.
4. Passed, failed, skipped and deselected counts.
5. Whether the run was local, clean-environment or CI.

Do not label a local run as CI, and do not turn software test results into medical performance claims.
