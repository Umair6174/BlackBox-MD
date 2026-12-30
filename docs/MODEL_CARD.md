# Model and System Card

## System

**Name:** BlackboxMD  
**Type:** Academic clinical decision-support research prototype  
**Primary domain:** Medical imaging and clinical-text processing  
**Status:** In development; not clinically validated

## Intended use

The project is intended for academic research, software engineering, model experimentation and evaluation of explainable AI workflows. It may be used for controlled demonstrations with synthetic or appropriately licensed and de-identified data.

It is not intended to diagnose, screen, triage, recommend treatment or replace a qualified healthcare professional.

## Components discussed in the project

- Specialist medical-image models for selected imaging modalities.
- Grad-CAM-style image explanations.
- BioBERT-based biomedical entity extraction from clinical text.
- Context-cue extraction and structured reporting concepts.

The full multimodal design is a project direction. The presence of a component in this card does not certify that it is fully implemented, trained, evaluated or production-ready.

## Known limitations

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

## Data and privacy

Use synthetic or properly de-identified data only. Do not upload patient-identifiable information, medical reports, scans with burned-in identifiers, credentials or restricted datasets. Confirm dataset licences and redistribution rights before use.

## Licensing and data rights

No repository-wide open-source licence is asserted by this model card. The project is collaborative; obtain approval from the relevant contributors and institution before redistributing code or assets. Third-party models and datasets remain subject to their own licences and terms.
