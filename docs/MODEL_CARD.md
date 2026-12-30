# Model and System Card

## System

**Name:** BlackBox MD  
**Type:** Collaborative academic research prototype  
**Primary domain:** Medical imaging, explainability and clinical-text processing  
**Status:** In development; not clinically validated

## Intended use

The project is intended for academic research, software engineering, model experimentation and evaluation of explainable AI workflows. It may be used for controlled demonstrations with synthetic or appropriately licensed and de-identified data.

It is not intended to diagnose, screen, triage, recommend treatment or replace a qualified healthcare professional.

## Applications and components

The repository contains two separate applications:

- **Phase 1:** standalone four-class 2D lung CT classifier with Grad-CAM and report generation.
- **Phase 2:** specialist chest X-ray, lung CT and cardiac MRI model paths; optional BioBERT disease-entity extraction and deterministic context cues; structured reporting; and an ultrasound upload workflow whose analysis model is still in development.

The Phase 2 image models operate independently. There is no trained cross-modality fusion model. The presence of a component in this card does not certify that it is fully implemented, trained, evaluated or production-ready.

## Known limitations

- The image models use limited datasets and have documented class-level weaknesses and possible data overlap.
- The MRI model uses one 2D slice per patient and has weak reported performance.
- The Phase 2 CT v3 model has low recall for large cell carcinoma.
- Synthetic NLP evaluation is small and does not represent real-world clinical documentation.
- Entity extraction can produce false positives and may miss relevant phrases.
- Negation, temporality, experiencer and family-history attribution require further work.
- Explanations such as heatmaps and highlighted phrases can be misleading.
- Performance may vary by institution, population, language, scanner, image quality and documentation practice.
- No clinical validation, prospective study or regulatory authorization is claimed.

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| False positive or missed finding | Human review; do not use as a standalone decision |
| Negated/history/family mention misattributed | Explicit assertion, temporality and experiencer evaluation |
| Spurious visual attention | Expert review and shortcut-learning checks |
| Data exposure | De-identification, access controls, no patient data in Git |
| Unsupported generated statement | Ground outputs in structured evidence and validate references |
| Misleading confidence | Report model limitations and avoid interpreting probability as clinical certainty |

## Data and privacy

Use synthetic or properly de-identified data only. Do not upload patient-identifiable information, medical reports, scans with burned-in identifiers, credentials or restricted datasets. Phase 2 has no authentication and is intended for local research use only. Confirm dataset licences and redistribution rights before use.

## Licensing and data rights

A root `LICENSE` file containing MIT License text is present in this repository, and the Phase 1 subproject has its own licence file. However, this repository combines collaborative project code, upstream-derived components, third-party models and datasets. The root licence must not be assumed to override separate upstream, dataset, model-checkpoint, institutional or contributor terms. Confirm ownership and redistribution permission with the relevant contributors and rights holders before reuse. No licence grants permission to redistribute restricted medical data or model assets.
