# BlackboxMD
### Explainable multimodal AI for clinical decision support

BlackboxMD is a collaborative academic project exploring how specialist medical-imaging models, clinical history and biomedical text can contribute to a unified, explainable patient-level view.

> **Research prototype — not for clinical use.** This project is not a medical device, does not provide diagnoses and must not be used to make patient-care decisions.

[![Python](https://img.shields.io/badge/Python-3.x-blue)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Research%20Prototype-orange)]()

## The idea

Medical images, clinical notes and patient history each provide only part of the picture. BlackboxMD explores a modular approach: route each imaging modality to a specialist model, extract relevant context from clinical information, and present evidence for qualified clinician review.

The longer-term concept spans chest X-ray, chest CT, cardiac MRI and lung ultrasound. The current codebase is an evolving prototype; not every subsystem in the concept architecture is necessarily implemented or production-ready.

## What the project explores

- **Medical image analysis:** specialist deep-learning workflows for chest imaging.
- **Explainability:** visual evidence such as Grad-CAM to inspect image-model attention.
- **Clinical NLP:** BioBERT-based biomedical entity recognition and clinical-context extraction.
- **Patient context:** combining relevant symptoms, history and findings without treating text extraction as diagnosis.
- **Structured reporting:** separating model-derived evidence from natural-language presentation.
- **Engineering evaluation:** automated tests and small, explicitly scoped experiments.

## Architecture at a glance

```mermaid
flowchart TD
    A[Clinical inputs] --> B[Validation and preprocessing]
    I[Medical images] --> B
    B --> C[Specialist imaging models]
    C --> D[Explainability artifacts]
    A --> E[Clinical NLP: BioBERT]
    E --> F[Entities and context cues]
    D --> G[Evidence assembly]
    F --> G
    G --> H[Structured review output]
    H --> J[Clinician review]
```

This is a conceptual overview, not a claim that every block is fully implemented. See [Architecture](docs/ARCHITECTURE.md).

## BioBERT integration and evaluation

Phase 2 adds a biomedical NLP path using the Hugging Face checkpoint `Umesh/biobert-finetuned-ncbi`. The pipeline is intended to extract biomedical entities and context cues from clinical text. It complements image analysis; it does not independently establish a diagnosis.

**Evaluation caveat:** the available evaluation bundle contains 12 synthetic cases for rule-based context-cue evaluation. Its reported cue results were 23 true positives, 0 false positives and 2 false negatives (precision 100%, recall 92%, F1 95.83%; exact-case accuracy 83.33%). A separate one-note BioBERT inference spot-check reported 2 true positives, 2 false positives and 0 false negatives (precision 50%, recall 100%, F1 66.67%). The BioBERT spot-check is not a full 12-case model benchmark. These small synthetic checks are not clinical performance claims.

The manual explanation review reported 16/24 factual-consistency checks (66.67%), highlighting the need for better negation and family-history attribution. Details and limitations: [BioBERT evaluation](docs/BIOBERT_EVALUATION.md).

## Test status

The developer reported these local test runs:

| Test suite | Result |
|---|---:|
| `tests/test_biobert.py` | 7 passed |
| `tests/test_reporting.py` | 24 passed |
| `tests/test_backend.py` | 48 passed |
| **Total** | **79 passed** |

These are reported local results, not a claim that CI has run on this GitHub repository. See [Testing](docs/TESTING.md).

## Repository guide

| Path | Description |
|---|---|
| `docs/ARCHITECTURE.md` | System design and implementation boundaries |
| `docs/BIOBERT_EVALUATION.md` | Synthetic evaluation results and limitations |
| `docs/TESTING.md` | Test commands and interpretation |
| `docs/MODEL_CARD.md` | Intended use, limitations and risks |
| `docs/CONTRIBUTING.md` | Contribution and data-safety guidance |
| `.gitignore` | Local, secret and data exclusions |

## Getting started

The complete runnable Phase 2 source snapshot is being prepared for this repository. Once it is added, this section will be updated to match its actual dependency files, environment variables and run commands. Do not treat this documentation-first commit as a complete runnable application.

## Safety, privacy and responsible use

- Do not upload real patient records, identifiable scans, reports, credentials or private datasets.
- Use only data whose licence and redistribution terms permit the intended use.
- Keep API keys and local configuration in ignored environment files.
- Predictions and extracted entities may be wrong, incomplete or misleading.
- A qualified clinician must independently interpret all medical information.
- No clinical validation, regulatory approval or production readiness is claimed.

## Team and acknowledgements

BlackboxMD is a collaborative academic project developed at JNEC, MGM University. Project documentation identifies Shraddha Pardeshi (team lead), Syed Fatema Zohra, Piyush Kulkarni and Umair Syed, with guidance from Dr. Pramod Bhalerao.

Contributions and ownership should be confirmed with the team before external redistribution.

## License

No open-source licence has been applied yet. Until ownership and permissions are confirmed, all rights remain with the respective copyright holders. See [Model Card](docs/MODEL_CARD.md#licensing-and-data-rights).
