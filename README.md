# BlackBox MD
### Explainable multimodal AI research prototype for medical imaging

BlackBox MD is a collaborative academic project exploring how specialist medical-imaging models, explainability methods and biomedical text extraction can support a structured, clinician-reviewed view of evidence.

> **Research prototype — not for clinical use.** This software is not a medical device, does not provide diagnoses and must not be used to make patient-care decisions.

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Research%20Prototype-orange)]()
[![Repository](https://img.shields.io/badge/Repository-Public-brightgreen)](https://github.com/Umair6174/BlackBox-MD)

## Project overview

The repository contains two related application phases:

| Phase | Application | Main scope |
|---|---|---|
| **Phase 1** | Standalone lung CT application | Four-class 2D chest CT classification, Grad-CAM and explainability/reporting |
| **Phase 2** | Multimodal application | Chest X-ray, lung CT and cardiac MRI specialist models, ultrasound upload workflow, clinical-context extraction with BioBERT, structured reporting |

The applications are separate processes and both use port `8000`. Run only one at a time.

## Demo videos

- [Phase 1 — Lung CT application demo](4_Demo_Videos/Phase1_Lung_CT_App_demo.mp4)
- [Phase 2 — Multimodal application demo](4_Demo_Videos/Phase2_Multimodal_App_demo.mp4)

## What is implemented

### Phase 1 — Lung CT

- DenseNet-121-based four-class classification of a single 2D CT slice.
- Classes: adenocarcinoma, large cell carcinoma, squamous cell carcinoma and normal.
- Grad-CAM visualisation and image-coordinate attention summaries.
- Optional Integrated Gradients and SHAP paths.
- FastAPI backend, React frontend and PDF report generation.
- Model weights are downloaded separately; they are not stored in Git.

Phase 1 reports grouped five-fold cross-validation accuracy of **81.8% ± 9.8%** for the evaluated training recipe. This is not a clinical performance claim and does not establish the performance of every served checkpoint. The project documentation discusses split limitations and shortcut-learning risks.

### Phase 2 — Multimodal

| Component | Implemented workflow | Reported evaluation (with limitations) |
|---|---|---|
| Chest X-ray | Pneumonia vs normal classifier with Grad-CAM | 89.4% accuracy and 0.972 AUROC on the dataset's 624-image test folder; specificity 72.6%, with possible patient overlap |
| Lung CT | Four-class slice classifier with standardisation and Grad-CAM | v3: 64.6% accuracy on 178 held-out slices; large-cell recall is weak |
| Cardiac MRI | Five-group classifier using one 2D slice from each patient volume | 56% accuracy on 50 test patients; wide uncertainty and weak class-wise results |
| Lung ultrasound | Clip upload and validation | Model is not implemented; status is shown as in development |
| Biomedical NLP | Optional BioBERT disease NER plus deterministic context-cue extraction | 12 synthetic notes: BioBERT disease NER F1 72.22% (13 TP, 10 FP, 0 FN); deterministic cue F1 95.83%; not a clinical benchmark |
| Reporting | Structured JSON/text/PDF report with separate image and text evidence | Template/rule-based reporting; not a diagnosis |

The models are independent. Uploading a second scan does not fuse modalities or alter the first model's prediction. See the Phase 2 documentation for dataset, split, metric and model-specific caveats.

## BioBERT integration

Phase 2 uses the Hugging Face checkpoint [`Umesh/biobert-finetuned-ncbi`](https://huggingface.co/Umesh/biobert-finetuned-ncbi) for biomedical disease-entity recognition. Deterministic patterns separately extract selected context cues such as symptoms, smoking/tobacco, family history, medication and comorbidity.

Clinical text is optional. Extracted context is reported separately and is **not passed into the image CNNs or used to change their probabilities**. Entity extraction does not reliably resolve negation, temporality or experiencer and must be reviewed.

The repository includes the BioBERT adapter, tests, evaluation script, synthetic evaluation data and result files. The 12-case synthetic evaluation is an engineering check only: strict exact-phrase NER precision 56.52%, recall 100%, F1 72.22%; deterministic context-cue F1 95.83%. Manual explanation factual consistency was 16/24 (66.67%). See [BioBERT integration results](2_Phase2_Multimodal_App/docs/biobert_integration_results.md) and the [engineering evaluation](docs/BIOBERT_EVALUATION.md).

## Architecture at a glance

```mermaid
flowchart TD
    A[Medical images] --> B[Validation and preprocessing]
    B --> C[Modality-specific image models]
    C --> D[Predictions and Grad-CAM evidence]
    E[Optional clinical text] --> F[BioBERT disease NER]
    E --> G[Deterministic context cues]
    F --> H[Separate clinical-context evidence]
    G --> H
    D --> I[Structured report assembly]
    H --> I
    I --> J[Human review]
```

This diagram is a high-level view of Phase 2. The image models are separate; there is no trained multimodal fusion model. Ultrasound upload is present, but its analysis model is not implemented.

## Getting started

### Requirements

- Windows is the supported one-click setup path.
- Python 3.11 is recommended.
- Internet access is needed on first run to install Python packages and download model weights.
- Node.js is needed on the first Phase 2 launch to install frontend packages and build the React app. The generated `dist/` build is not committed.
- Allow sufficient disk space for Python dependencies, frontend dependencies and model checkpoints.

### Run Phase 2 (recommended starting point)

From the repository root, double-click:

```text
START_Phase2_Multimodal_App.bat
```

Or run in PowerShell:

```powershell
.\START_Phase2_Multimodal_App.bat
```

The launcher calls `2_Phase2_Multimodal_App/run.bat`. On first run it creates a virtual environment, installs the dependencies, downloads available model weights with SHA-256 verification, builds the frontend and starts the FastAPI server at [http://127.0.0.1:8000](http://127.0.0.1:8000). The first setup can take several minutes. If setup is interrupted, run it again.

### Run Phase 1 (standalone lung CT)

Phase 1 has a separate environment. Before first launch, open PowerShell in `1_Phase1_Lung_CT_App` and download its CT checkpoint:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu
python scripts/download_weights.py densenet121_v2.pth
```

Then return to the repository root and double-click `START_Phase1_Lung_CT_App.bat`, or run `run.bat` from the Phase 1 folder. The app starts at [http://127.0.0.1:8000](http://127.0.0.1:8000).

### Manual Phase 2 setup

From `2_Phase2_Multimodal_App`:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd frontend
npm ci
npm run build
cd ..
python models/ct/infer.py --download-weights
python scripts/download_weights.py
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

On Linux/macOS, activate the environment with `source .venv/bin/activate`. The batch launcher is Windows-specific; the manual commands are the starting point for other platforms.

## Tests

### Phase 2

Run from `2_Phase2_Multimodal_App` after installing `requirements-dev.txt`:

```powershell
pip install -r requirements-dev.txt
python -m pytest tests/test_biobert.py -v
python -m pytest tests/test_reporting.py -v
python -m pytest tests/test_backend.py -v
```

The developer reported **7 BioBERT tests, 24 reporting tests and 48 backend tests passing (79 total)** in local Windows runs. These are reported local results, not a claim that GitHub Actions has run or that the tests were reproduced in a clean environment. Some real-model tests require weights and sample data.

### Phase 1

See [Phase 1 testing documentation](1_Phase1_Lung_CT_App/docs/TESTING.md) for the fast test suite, weight-dependent tests, lint and CI details.

## Repository guide

| Path | Contents |
|---|---|
| `1_Phase1_Lung_CT_App/` | Standalone lung CT application |
| `2_Phase2_Multimodal_App/` | Multimodal app: backend, frontend, image models, BioBERT, reporting and tests |
| `4_Demo_Videos/` | Recorded demonstrations of both phases |
| `6_Reports_Poster_and_Scripts/` | Project poster and presentation material |
| `7_Older_Planning_Documents/` | Earlier SRS, case study and planning documents; some may be superseded |
| `docs/ARCHITECTURE.md` | Cross-phase architecture overview and implementation boundaries |
| `docs/BIOBERT_EVALUATION.md` | BioBERT and context-cue evaluation summary |
| `docs/TESTING.md` | Reported Phase 2 test runs and caveats |
| `docs/MODEL_CARD.md` | Intended use, limitations, risks and data-rights notes |
| `docs/CONTRIBUTING.md` | Contribution and data-safety guidance |

Each application also contains component-specific READMEs and model documentation.

## Safety, privacy and responsible use

- **Do not upload real patient data.** The Phase 2 backend has no authentication and is intended for local research use only.
- Use synthetic or properly de-identified test data. Do not commit patient identifiers, reports, scans with burned-in identifiers, private datasets or credentials.
- Model outputs, probabilities, Grad-CAM maps and extracted entities may be wrong, incomplete or misleading.
- Grad-CAM indicates image regions that influenced a model output; it is not lesion segmentation or anatomical localisation.
- A normal model output does not establish that a patient is healthy.
- A qualified clinician must independently interpret all medical information.
- No clinical validation, regulatory approval, hospital integration or production readiness is claimed.

## Team and acknowledgements

BlackBox MD is a collaborative academic project developed at JNEC, MGM University. Project documentation identifies Shraddha Pardeshi, Syed Fatema Zohra, Piyush Kulkarni and Umair Syed as contributors, with guidance from Dr. Pramod Bhalerao. Refer to the relevant project materials and confirm contributor permissions before redistributing team-owned work.

## Licensing

The repository contains a root MIT license file, alongside a Phase 1 subproject license and third-party model/dataset assets with their own terms. The root license must not be assumed to override upstream code, dataset, checkpoint, institutional or contributor restrictions. Confirm ownership and redistribution rights for each component before reuse. See [Model Card — licensing and data rights](docs/MODEL_CARD.md#licensing-and-data-rights).
