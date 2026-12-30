---
title: BlackboxMD — Phase 1 Lung CT
emoji: 🫁
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
pinned: false
short_description: Lung CT classification demo, research prototype
---

![BlackboxMD](docs/images/banner.svg)

[![CI](https://github.com/shraddhauser/BlackboxMD/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/shraddhauser/BlackboxMD/actions/workflows/ci.yml)
![Python 3.11](https://img.shields.io/badge/python-3.11-blue)
[![Code licence: MIT](https://img.shields.io/badge/code%20licence-MIT-green)](LICENSE)

> **Repository note:** This Phase 1 application is included as a subproject in the [BlackBox MD monorepo](https://github.com/Umair6174/BlackBox-MD). Phase 2 is in the sibling folder `../2_Phase2_Multimodal_App/`; it is not a separate branch of this repository.

BlackboxMD classifies a 2D chest CT image into four classes (adenocarcinoma, large cell carcinoma, squamous cell carcinoma, normal) and shows what influenced the model: a Grad-CAM overlay, template-based text and a PDF report. It is a student research prototype, **not a medical device**.

## Phase 2: multimodal application

The related Phase 2 application is located at [`../2_Phase2_Multimodal_App/`](../2_Phase2_Multimodal_App/README.md) in this repository. It adds separate specialist workflows for chest X-ray, lung CT and cardiac MRI, optional BioBERT disease-entity extraction and structured reporting. Ultrasound clip upload is present, but its analysis model is still in development.

Phase 2 has its own backend, frontend, dependencies, model-download scripts and documentation. Start it from the monorepo root with `START_Phase2_Multimodal_App.bat`, or read its [quick start](../2_Phase2_Multimodal_App/README.md#quick-start--windows).

## Demo

- [Phase 1 lung CT demo video](../4_Demo_Videos/Phase1_Lung_CT_App_demo.mp4)
- [Phase 2 multimodal demo video](../4_Demo_Videos/Phase2_Multimodal_App_demo.mp4)

Screenshots and evaluation figures in `docs/images/` illustrate selected development runs. They are not evidence of clinical performance.

## The problem

An image classifier returns a class and a percentage, but not why. Without that, a person cannot see whether the model looked at a plausible part of the scan or at an artifact. Explanations bring a second risk: a colourful map or fluent sentence can make a wrong prediction look convincing. Reported accuracy can mislead too, when copies of the same scan are in both training and test data. This project attempts to show model attention plainly and measure performance with explicit limitations.

## What is built

- Four-class prediction with class probabilities.
- Grad-CAM by default; Integrated Gradients and SHAP are optional paths.
- Template-based text that repeats measured values rather than generating a free-form diagnosis.
- PDF report with the image, overlay, probabilities and disclaimer.
- Degraded mode: without usable weights the API does not return a fabricated prediction.

## Architecture

```mermaid
flowchart LR
    U["CT image<br/>PNG/JPEG"] --> P["Preprocess<br/>256×256"]
    P --> D["DenseNet-121"]
    D --> S["Softmax / T"]
    D --> G["Grad-CAM"]
    G --> F["Heatmap<br/>features"]
    S --> T["Template<br/>text"]
    F --> T
    G --> O["Overlay"]
    T --> R["UI and PDF"]
    O --> R
```

1. FastAPI validates the upload.
2. DenseNet-121 produces four class logits.
3. Softmax with the configured temperature produces class probabilities.
4. Grad-CAM visualises image regions that influenced the predicted class.
5. Fixed templates turn measured values into explanatory text.
6. The React UI shows the result and ReportLab builds the PDF.

See [architecture](docs/ARCHITECTURE.md) and [API](docs/API.md).

## Results

The grouped five-fold cross-validation results for the v3 training recipe are:

| Result | Value |
|---|---:|
| Accuracy | 81.8% ± 9.8% |
| Macro-F1 | 0.819 ± 0.107 |
| ECE, raw softmax | 0.096 ± 0.027 |
| ECE, after temperature scaling | 0.131 ± 0.088 |

Values are mean ± standard deviation over five folds. The fold-level accuracy ranged from 69.7% to 94.0%. Temperature scaling did not improve mean ECE in this evaluation. The older v2 single-split result is known to be inflated by near-duplicate overlap and must not be presented as a reliable generalisation estimate.

These are dataset-specific research results, not clinical diagnostic accuracy. The dataset has no patient identifiers, so grouping only approximates patient-level separation. There is no external validation. See [Model Card](docs/MODEL_CARD.md) and [Dataset notes](docs/DATASET.md).

## Quick start

Requires Python 3.11 and an internet connection for dependency and checkpoint downloads. Run from this folder.

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu
python scripts/download_weights.py densenet121_v2.pth
python server.py
```

Or, after downloading the checkpoint and installing dependencies, run `run.bat`. From the monorepo root, `START_Phase1_Lung_CT_App.bat` calls this launcher.

**Linux/macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu
python scripts/download_weights.py densenet121_v2.pth
python server.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). The Phase 1 checkpoint is downloaded separately and is not committed to Git. The sample image directory and generated example reports are also excluded from this monorepo snapshot; use an appropriately licensed PNG/JPEG image for a local test.

## Running tests

```bash
pip install -r requirements-dev.txt --extra-index-url https://download.pytorch.org/whl/cpu
python -m pytest
```

See [testing](docs/TESTING.md) for the expected test counts, CI scope and coverage notes.

## Project structure

```text
├── server.py            FastAPI app and API
├── xai/                 model loading, Grad-CAM/IG/SHAP, features, text, PDF
├── frontend/            React UI source and Vite configuration
├── ml_common.py         shared model, transforms and data code
├── train.py             training (v2 split or --cv 5)
├── evaluate.py          metrics
├── scripts/             split, duplicate grouping, weight download and smoke run
├── data_splits/         split and fold licence documentation; CSVs are not included
├── models/              calibration.json; checkpoints are downloaded separately
├── results/             metrics and logs; generated PDFs and prediction exports are excluded
├── notebooks/           Colab training and evaluation notebook
├── tests/               unit, integration and data tests
└── docs/                technical documentation and figures
```

## Limitations

- One public dataset of 2D slices; no patient IDs and no external validation.
- Class-level recall varies, especially for large cell carcinoma.
- Image-coordinate attention is not anatomical localisation or lesion segmentation.
- Attention maps have not been compared with expert annotations.
- Confidence estimates are not reliably calibrated.
- No authentication or rate limit; use locally with non-identifying data only.

## Credits and data

The Phase 1 subproject documentation credits the Chest CT-Scan images dataset by Mohamed Hany on Kaggle. Dataset-derived material is subject to the terms described in [Dataset](docs/DATASET.md) and [data split licence notes](data_splits/LICENSE.md). Follow the dataset's licence and terms.

## Licence and contributors

See the Phase 1 [LICENSE](LICENSE) and [CONTRIBUTORS](CONTRIBUTORS.md). This subproject is included in a collaborative monorepo; confirm rights for each contribution and third-party asset before redistribution.

## Disclaimer

BlackboxMD is an experimental research prototype. It is **not a medical device and is not intended to diagnose, treat, cure or prevent any disease**. Do not use its output as a substitute for professional medical evaluation.
