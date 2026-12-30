# BlackboxMD
### Explainable multimodal AI for clinical decision support

BlackboxMD is a team-built clinical decision-support project exploring how specialist medical-imaging models, clinical history and biomedical text can contribute to a unified, explainable patient-level view.

> **Research prototype — not for clinical use.** BlackboxMD is an academic engineering project. It is not a medical device, does not provide diagnoses, and must not be used to make patient-care decisions.

[![Python](https://img.shields.io/badge/Python-3.x-blue)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Research%20Prototype-orange)]()
[![Tests](https://img.shields.io/badge/Tests-79%20passed-brightgreen)]()

---

## The idea

Medical imaging, clinical notes and patient history each provide only part of the picture. BlackboxMD explores a modular approach: route each imaging modality to a specialist model, extract relevant context from structured and unstructured clinical information, and present evidence in a form that a qualified clinician can review.

The longer-term concept spans chest X-ray, chest CT, cardiac MRI and lung ultrasound. The current repository snapshot should be treated as an evolving prototype; not every subsystem or integration in the concept architecture is necessarily implemented or production-ready.

## What this project explores

- **Medical image analysis:** specialist deep-learning workflows for chest imaging.
- **Explainability:** visual evidence such as Grad-CAM to help inspect image-model attention.
- **Clinical NLP:** BioBERT-based biomedical named-entity recognition and clinical-context extraction from text.
- **Patient context:** combining relevant symptoms, history and findings without treating text extraction as a diagnosis.
- **Structured reporting:** separating model-derived evidence from natural-language presentation.
- **Testing and evaluation:** automated tests and small, explicitly scoped engineering evaluations.

## Architecture at a glance

```mermaid
flowchart TD
    A[Clinical inputs] --> B[Input validation and preprocessing]
    I[Medical images] --> B
    B --> C[Specialist imaging models]
    C --> D[Explainability: Grad-CAM]
    A --> E[Clinical NLP: BioBERT]
    E --> F[Clinical entities and context cues]
    D --> G[Evidence and context assembly]
    F --> G
    G --> H[Structured review output]
    H --> J[Clinician review]
```

This is a conceptual view of the system. See [Architecture](docs/ARCHITECTURE.md) for the distinction between the broader design and the implemented prototype.

## BioBERT integration

The Phase 2 work adds a biomedical NLP path using the Hugging Face model `Umesh/biobert-finetuned-ncbi`. It is intended to identify biomedical entities and derive context cues from clinical text. The NLP path is complementary to image analysis: it does not replace the imaging model, and it does not establish a diagnosis.

The evaluation bundle reports results on a small synthetic test set. These figures are engineering checks, not clinical performance claims:

| Evaluation | Result |
|---|---:|
| BioBERT exact-phrase entity precision | 56.52% |
| BioBERT exact-phrase entity recall | 100.00% |
| BioBERT exact-phrase entity F1 | 72.22% |
| Clinical-context cue precision | 100.00% |
| Clinical-context cue recall | 92.00% |
| Clinical-context cue F1 | 95.83% |
| Clinical-context exact-case accuracy | 83.33% |
| Automated tests across reported suites | 79 passed |

The synthetic evaluation is small and has known limitations, including negation handling, smoking-status patterns, family-history attribution and entity-boundary/filtering errors. Full methodology and caveats: [BioBERT evaluation](docs/BIOBERT_EVALUATION.md).

## Test status

The following local test runs were reported for the project snapshot:

- `tests/test_biobert.py`: 7 passed
- `tests/test_reporting.py`: 24 passed
- `tests/test_backend.py`: 48 passed

Total: **79 passed** across these three suites. These are unit/integration test results, not evidence of clinical validity. Commands and reproducibility notes: [Testing](docs/TESTING.md).

## Repository guide

| Path | Description |
|---|---|
| `docs/ARCHITECTURE.md` | System design, components and implementation boundaries |
| `docs/BIOBERT_EVALUATION.md` | Synthetic evaluation results and limitations |
| `docs/TESTING.md` | Test commands and interpretation |
| `docs/MODEL_CARD.md` | Intended use, limitations and risk considerations |
| `.gitignore` | Common local, secret and data exclusions |

## Getting started

The exact setup depends on the current Phase 2 source snapshot. Before running the application:

1. Use a supported Python version matching the project dependency files.
2. Create and activate a virtual environment.
3. Install dependencies from the supplied requirements or lock file, if present.
4. Configure required environment variables locally; never commit credentials.
5. Run the tests described in [Testing](docs/TESTING.md).

The complete application source and its exact setup commands will be added after the latest Phase 2 archive is reviewed and merged. Do not assume this documentation-only commit contains the runnable application.

## Safety, privacy and responsible use

- Do not upload real patient records, identifiable scans, reports, credentials or private datasets to this repository.
- Use only data whose licence and redistribution terms permit the intended use.
- Keep API keys and local configuration in ignored environment files.
- Predictions and extracted entities may be wrong, incomplete or misleading.
- A qualified clinician must independently interpret all medical information.
- This research prototype has not been established as safe, effective or clinically validated.

## Team and acknowledgements

BlackboxMD is a collaborative academic project developed at JNEC, MGM University. The project concept and team documentation identify Shraddha Pardeshi (team lead), Syed Fatema Zohra, Piyush Kulkarni and Umair Syed, with guidance from Dr. Pramod Bhalerao.

Contributions and ownership should be confirmed with the team before external redistribution.

## License

No open-source licence has been applied yet. Until the team confirms ownership and permissions, all rights remain with the respective copyright holders. See [LICENSE status](docs/MODEL_CARD.md#licensing-and-data-rights).
