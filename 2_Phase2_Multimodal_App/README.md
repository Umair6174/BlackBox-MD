# BlackBox MD — Phase 2 Multimodal Application

Explainable AI research prototype for medical images and optional clinical-text context. **Not a medical device and not for clinical use.** The Phase 2 application is one component of the [BlackBox MD repository](https://github.com/Umair6174/BlackBox-MD); run commands in this README from this folder unless stated otherwise.

## Implemented components

| Folder / workflow | Functionality | Status and caveats |
|---|---|---|
| `models/xray/` | Chest X-ray pneumonia vs normal classifier (DenseNet-121), inference and Grad-CAM | Reported test accuracy 89.4%, AUROC 0.972 and specificity 72.6% on 624 images; possible patient overlap |
| `models/ct/` | Four-class lung CT classifier, slice standardisation and Grad-CAM | v3 reported 64.6% accuracy on 178 held-out slices; large-cell carcinoma recall is weak |
| `models/mri/` | Five-class ACDC cardiac MRI classifier using one 2D slice per patient | Reported 56% accuracy on 50 test patients; weak model with a wide interval |
| `backend/` | FastAPI upload validation, modality routing, analysis and storage | Local research service; no authentication |
| `frontend/` | React dashboard for uploads, results, context and PDF report | Built by `run.bat` on first launch |
| `reporting/` | Fixed six-section report and structured evidence-grounded explanations | Template/rule-based; image evidence and clinical context remain separate |
| `nlp/` | Lazy BioBERT disease NER and deterministic context-cue extraction | Optional enrichment; not a general clinical-note understanding model |
| Ultrasound | MP4/WebM upload and validation | Model is not implemented; UI reports "in development" |
| `evaluation/`, `tests/`, `docs/` | Synthetic evaluation artifacts, automated tests and implementation notes | See limitations in the linked evaluation reports |

The image models are independent. There is no trained cross-modality fusion model: uploading two scans does not change either model's prediction. See [the one-scan vs two-scan check](docs/results/single_vs_two_scans.md).

## Quick start — Windows

From this folder, run:

```bat
run.bat
```

Or from the repository root, double-click `START_Phase2_Multimodal_App.bat`.

On first launch, `run.bat`:

1. Creates `.venv` and installs `requirements.txt`.
2. Downloads the CT v2 checkpoint and the X-ray, MRI and CT v3 checkpoints when missing. Downloaded files are checked against expected SHA-256 hashes.
3. Installs frontend dependencies and builds the React app if `frontend/dist/index.html` is absent.
4. Starts FastAPI at [http://127.0.0.1:8000](http://127.0.0.1:8000).

First setup needs internet and may take several minutes. Node.js is required when the frontend must be built. If a download fails, run `run.bat` again; unavailable model weights leave the corresponding modality as "not analysed". Stop the server with Ctrl+C.

To rebuild the frontend after changing its source:

```bat
run.bat rebuild
```

Do not run Phase 1 and Phase 2 at the same time; both use port 8000.

## Manual setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Build the frontend
cd frontend
npm ci
npm run build
cd ..

# Download checkpoints (SHA-256 verified)
python models/ct/infer.py --download-weights
python scripts/download_weights.py

# Start the API and built frontend
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

For Linux/macOS, activate the virtual environment with `source .venv/bin/activate`. The supplied `run.bat` launcher is Windows-specific.

For frontend development, start the backend in one terminal and run `npm ci && npm run dev` from `frontend/` in another. See [frontend README](frontend/README.md).

## Configuration and data

- Copy `.env.example` to `.env` only if local configuration is needed.
- `.env`, datasets, uploads, runtime files and model checkpoints are excluded from Git.
- The first context-enabled analysis may download the BioBERT checkpoint from Hugging Face.
- Do not enter real patient data or direct identifiers. The API has no authentication and is intended for local use only.

## BioBERT and clinical context

The committed 12-case synthetic evaluation reported BioBERT disease-NER precision 56.52%, recall 100% and F1 72.22% under strict exact-phrase matching. The deterministic cue extractor reported F1 95.83%; manual explanation factual consistency was 16/24 (66.67%). These are small engineering checks, not clinical performance claims. See [the evaluation report](docs/biobert_integration_results.md).\n\nThe default checkpoint is [`Umesh/biobert-finetuned-ncbi`](https://huggingface.co/Umesh/biobert-finetuned-ncbi), a disease named-entity recognition model. It is loaded lazily when optional clinical context is submitted. Deterministic phrase patterns separately detect selected cues such as symptoms, smoking/tobacco, family history, medication and comorbidity.

The original note is not persisted verbatim, but extracted entity strings and context cues are included in the report. These remain health-related information. Negation, temporality and experiencer are not reliably resolved. Context does not enter the image CNNs or change their probabilities.

- [BioBERT implementation and verification](docs/biobert_integration_results.md)
- [Biomedical NLP module](nlp/README.md)
- [Repository-level BioBERT evaluation](../docs/BIOBERT_EVALUATION.md)

## Model documentation

- [Chest X-ray](models/xray/README.md)
- [Lung CT](models/ct/README.md)
- [Cardiac MRI](models/mri/README.md)
- [Backend and API](backend/README.md)
- [Reporting](reporting/README.md)

## Tests

Install development dependencies and run from this folder:

```powershell
pip install -r requirements-dev.txt
python -m pytest
```

Selected suites reported passing in the developer's local Windows environment:

```powershell
python -m pytest tests/test_biobert.py -v
python -m pytest tests/test_reporting.py -v
python -m pytest tests/test_backend.py -v
```

The reported results were 7, 24 and 48 passing tests respectively. These are local results, not a claim of GitHub Actions or clean-environment verification. Tests requiring real model weights or sample data have additional prerequisites.

## Safety notice

This is an academic research prototype. It is not validated for diagnosis, screening, triage or treatment. Model probabilities and Grad-CAM maps can be misleading. A qualified clinician must independently interpret all medical information. Never upload real patient records or identifiers.
