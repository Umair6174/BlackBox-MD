# BlackboxMD Architecture

## 1. System overview

BlackboxMD is designed as a modular clinical decision-support research system. Its central design principle is to keep modality-specific analysis separate, then assemble model evidence and relevant patient context into a structured output for clinician review.

The project concept covers four specialist imaging pathways:

| Pathway | Input | Intended analysis | Explanation concept |
|---|---|---|---|
| Lung X-ray | Chest radiograph | Selected thoracic findings | Grad-CAM heatmap |
| Lung CT | Chest CT volume | Selected pulmonary findings | Slice-level evidence |
| Heart MRI | Cardiac MRI | Cardiac structure/function | Segmentation and measurements |
| Effusion ultrasound | Multi-frame lung ultrasound | Pleural-effusion cues | Key-frame/temporal evidence |

This table describes the broader system design. It must not be interpreted as confirmation that every specialist is implemented, trained, calibrated or clinically evaluated in the current code snapshot.

## 2. Context analysis

The context layer is intended to complement image-derived findings:

- Structured patient history and observations can be processed by a tabular model.
- BioBERT-based NLP can extract biomedical entities and context cues from prior clinical text.
- Prior studies may eventually support longitudinal comparison.

The Phase 2 BioBERT integration is a text-processing component. Entity extraction is not equivalent to clinical interpretation. Negation, temporality, experiencer and family-history attribution require careful handling and validation.

## 3. Evidence assembly

The conceptual flow is:

1. Validate and preprocess inputs.
2. Route each imaging study to its modality-specific specialist.
3. Produce model findings and available explainability artifacts.
4. Extract relevant context from clinical text and structured history.
5. Associate evidence while preserving its source and uncertainty.
6. Generate a structured output for qualified human review.

A natural-language generator, where used, should verbalize validated structured evidence rather than invent findings. Any generated statement should be traceable to a source finding.

## 4. Explainability

Grad-CAM is intended to provide a visual indication of image regions that influence a model output. A heatmap is not proof that the model has learned clinically meaningful features. It must be reviewed for shortcut learning, artifacts and spurious correlations.

For text, highlighted entity spans can show which phrases were extracted. Highlighting alone does not establish that a phrase is relevant, current, affirmed or attributable to the patient.

## 5. Data flow and privacy

The workflow should use de-identified or synthetic data during development. Original medical images and records must not be committed to source control. Dataset acquisition, access and redistribution must follow each source's licence and terms.

Secrets belong in local environment files or approved secret stores. Only variable names and safe placeholders may appear in example configuration.

## 6. Implementation boundaries

The repository README and evaluation documentation distinguish between:
- **Project vision:** the full multi-modality patient-level system.
- **Implemented prototype:** the code actually present in the checked-out source.
- **Evaluated behavior:** only the components and test cases for which evidence is available.

Do not claim deployment, hospital integration, regulatory approval, clinical validation or end-to-end multi-modal performance unless supported by reproducible evidence.
