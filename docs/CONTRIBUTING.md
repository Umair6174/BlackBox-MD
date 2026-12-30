# Contributing

Thanks for your interest in BlackboxMD. This is a collaborative academic research project. Please coordinate with the project team before making changes that affect shared components or publishing project materials.

## Development principles

- Keep modality-specific code modular.
- Preserve provenance and uncertainty for extracted findings.
- Do not silently convert text mentions into confirmed diagnoses.
- Add tests for new behavior and regression cases for known failures.
- Document model versions, preprocessing, thresholds and evaluation datasets.
- Keep project vision separate from implemented functionality.

## Data and security rules

Never commit:
- patient-identifiable information or medical records;
- raw or de-identified medical scans unless the team has explicitly approved the data and its licence permits redistribution;
- API keys, passwords, tokens or private certificates;
- model checkpoints or large datasets without explicit approval and a suitable distribution strategy.

Use synthetic fixtures for tests wherever possible. Keep secrets in local environment files that are excluded by `.gitignore`.

## Pull requests

1. Explain the problem and proposed change.
2. Describe how the change was tested.
3. Include relevant limitations or known failure cases.
4. Confirm that no restricted data, credentials or unlicensed assets are included.
5. Request review from the relevant component owner.
