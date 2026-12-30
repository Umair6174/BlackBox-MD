# Phase 2 documentation

This folder contains implementation notes, evaluation artifacts and presentation material for the multimodal application.

## Implementation and evaluation

- [BioBERT integration results](biobert_integration_results.md) — model selection, data flow, guardrails and verification performed.
- [One scan vs two scans](results/single_vs_two_scans.md) — experiment checking that independent modality models do not change each other's predictions.
- [Raw one-scan vs two-scan results](results/single_vs_two_scans.json) — machine-readable values used by the comparison note.

## Presentation

- [Presentation scripts](presentation_scripts.md) — prepared speaking notes. Treat these as presentation material, not as a substitute for the implementation documentation.

## More detailed references

- [Phase 2 README](../README.md) — setup, component map and limitations.
- [Backend/API](../backend/README.md)
- [Reporting](../reporting/README.md)
- [Biomedical NLP](../nlp/README.md)
- [Chest X-ray model](../models/xray/README.md)
- [Lung CT model](../models/ct/README.md)
- [Cardiac MRI model](../models/mri/README.md)
- [Repository-level BioBERT evaluation](../../docs/BIOBERT_EVALUATION.md)

All evaluation numbers are scoped to the datasets and experiments described in their respective documents. They are not clinical validation.
