# BlackBox MD Architecture

## 1. Repository and application boundaries

This repository contains two related but separately runnable applications:

| Application | Source folder | Main entry point | Scope |
|---|---|---|---|
| Phase 1 — standalone lung CT | `1_Phase1_Lung_CT_App/` | `server.py` | Four-class 2D chest CT classification, explainability and PDF reporting |
| Phase 2 — multimodal prototype | `2_Phase2_Multimodal_App/` | `backend/main.py` | Separate X-ray, CT and MRI model paths, optional biomedical NLP, structured reporting and an ultrasound upload workflow |

Each phase has its own dependency files, runtime configuration and model checkpoints. Both default to port 8000; do not start them simultaneously.

## 2. Phase 1 — lung CT path

Phase 1 processes one 2D CT image per request:

1. The FastAPI service validates the uploaded PNG/JPEG.
2. The image is converted to RGB, resized and normalised.
3. DenseNet-121 produces logits for four classes.
4. Temperature-scaled softmax produces class probabilities when the matching calibration is available.
5. Grad-CAM produces an image-space visualisation for the predicted class.
6. Feature extraction measures image-coordinate properties of the heatmap.
7. Fixed templates turn measured values into explanatory text.
8. The React interface displays the result and ReportLab generates a PDF report.

Main code locations:

| Concern | Location |
|---|---|
| API and upload validation | `1_Phase1_Lung_CT_App/server.py` |
| Model, preprocessing and inference | `1_Phase1_Lung_CT_App/xai/xai_engine.py` |
| Heatmap feature extraction | `1_Phase1_Lung_CT_App/xai/feature_extractor.py` |
| Template explanation | `1_Phase1_Lung_CT_App/xai/nlp_explainer.py` |
| PDF generation | `1_Phase1_Lung_CT_App/xai/report_generator.py` |
| React UI | `1_Phase1_Lung_CT_App/frontend/` |

Grad-CAM indicates regions that influenced the model; it is not lesion segmentation or anatomical localisation. The model can return no prediction when a usable checkpoint is unavailable.

## 3. Phase 2 — multimodal paths

Phase 2 uses a FastAPI backend and a React frontend. Uploaded studies are validated and routed to separate modality-specific models.

| Modality | Code | Current boundary |
|---|---|---|
| Chest X-ray | `2_Phase2_Multimodal_App/models/xray/` | Pneumonia vs normal classifier |
| Lung CT | `2_Phase2_Multimodal_App/models/ct/` | Four-class 2D slice classifier; v3 standardisation is used when its checkpoint and metrics are present |
| Cardiac MRI | `2_Phase2_Multimodal_App/models/mri/` | Five-group classifier using one 2D slice from an end-diastole volume |
| Lung ultrasound | Upload validation in `backend/` and UI | Clip is accepted and stored; no analysis model is implemented |

There is **no trained cross-modality fusion model**. Each model produces its own result. A second scan does not change the first scan's prediction; see [the one-scan vs two-scan experiment](../2_Phase2_Multimodal_App/docs/results/single_vs_two_scans.md).

## 4. Phase 2 request flow

```mermaid
flowchart TD
    UI["React frontend"] --> API["FastAPI backend"]
    API --> VALIDATE["Upload validation and conversion"]
    VALIDATE --> ROUTER["Modality router"]
    ROUTER --> XR["X-ray model"]
    ROUTER --> CT["CT model"]
    ROUTER --> MRI["MRI model"]
    ROUTER --> US["Ultrasound: upload only"]
    XR --> EVIDENCE["Prediction and available Grad-CAM evidence"]
    CT --> EVIDENCE
    MRI --> EVIDENCE
    TEXT["Optional clinical context"] --> NLP["BioBERT disease NER"]
    TEXT --> CUES["Deterministic context-cue patterns"]
    NLP --> CONTEXT["Separate clinical-context evidence"]
    CUES --> CONTEXT
    EVIDENCE --> REPORT["Structured report assembly"]
    CONTEXT --> REPORT
    REPORT --> UI
```

Relevant implementation locations:

| Concern | Location |
|---|---|
| FastAPI application and routes | `2_Phase2_Multimodal_App/backend/main.py`, `backend/router.py` |
| Upload handling and storage | `backend/uploads.py`, `backend/store.py` |
| BioBERT adapter | `nlp/biobert.py` |
| Context-cue extraction and explanations | `reporting/explanations.py`, `reporting/knowledge.py` |
| Report assembly | `reporting/report.py` |
| PDF layout | `frontend/src/lib/report.js` |
| React application | `frontend/src/` |

## 5. Clinical text processing

The optional Phase 2 NLP path uses the Hugging Face checkpoint `Umesh/biobert-finetuned-ncbi` for biomedical disease-entity recognition. Deterministic phrase patterns separately detect selected context cues.

The original note is processed for the request and is not persisted verbatim. Extracted entities and cues are included in the report and remain health-related information. Entity recognition does not reliably resolve negation, temporality or experiencer. Text context is not passed into the image CNNs and does not alter their probabilities.

See [Biomedical NLP](../2_Phase2_Multimodal_App/nlp/README.md) and [BioBERT engineering evaluation](BIOBERT_EVALUATION.md).

## 6. Explainability and evidence boundaries

- Grad-CAM is a visual indication of image regions that influence a model output. It is not proof that the model learned clinically meaningful features.
- A heatmap is not a lesion boundary, segmentation mask or measured anatomical location.
- Extracted biomedical entities show that a phrase was recognised; they do not establish that a condition is current, affirmed or attributable to the patient.
- Structured reports keep model-derived image evidence and user-supplied context distinguishable.
- A normal model output means only that the model did not identify a finding within its limited class scope; it does not establish that a person is healthy.

## 7. Data flow, privacy and storage

Phase 2 stores uploads, heatmaps, findings and reports under `var/` by default; `BACKEND_DATA_DIR` can change the storage location. The runtime directory is excluded from Git. Phase 1 computes its request outputs in memory according to its subproject architecture documentation.

Use synthetic or properly de-identified data during development. Phase 2 has no authentication and is intended for local research use only. Do not commit patient identifiers, original medical records, restricted scans, credentials or private datasets. Follow each dataset and model's licence and terms.

## 8. Project vision vs implementation

Keep these three levels separate:

1. **Project vision:** a unified patient-level system that can consider multiple imaging modalities and clinical context.
2. **Implemented prototype:** the two applications and specific modality/NLP/reporting paths present in this repository.
3. **Evaluated behavior:** only the components, datasets, test cases and experiments with documented evidence.

Do not claim deployment, hospital integration, regulatory approval, clinical validation or end-to-end multimodal performance unless supported by reproducible evidence.
