# Phase 2 BioBERT integration — implementation and verification

**Implementation status:** integrated in source; real checkpoint inference and frontend production build remain to be verified in a fully provisioned environment.

## Model selection

Phase 2 uses [`Umesh/biobert-finetuned-ncbi`](https://huggingface.co/Umesh/biobert-finetuned-ncbi), a BioBERT checkpoint fine-tuned for disease NER on the NCBI Disease corpus. BioBERT is not itself a generic clinical note generator. This checkpoint's scope is disease entity extraction; deterministic patterns separately detect selected mentions of smoking/tobacco, symptoms, family history, medication and comorbidity.

The model card reports evaluation-set precision 0.8193, recall 0.8640, F1 0.8411 and accuracy 0.9856. These are upstream model-card results, **not independently reproduced on BlackboxMD data**. They should not be interpreted as clinical validation or as expected accuracy on this application's user-entered notes.

## Data flow

1. The frontend optionally submits up to 5,000 characters of pseudonymised clinical context with `POST /patients/{patient_ref}/analyze`.
2. The backend lazily loads the configured BioBERT token-classification pipeline only when context is provided.
3. BioBERT extracts disease mentions. Deterministic patterns separately extract limited context cues.
4. For each analysed study, the controlled explanation engine combines the CNN class/probability/status, existing Grad-CAM hotspot metadata and context mentions into a structured report row.
5. JSON/text/PDF reports display the two evidence streams separately. Clinical text is not sent into the CNN and does not change CNN probabilities.
6. The original note is not persisted verbatim. The report does retain extracted entity strings and cues; these are still health-related data and must be handled accordingly.

## Guardrails

- Grad-CAM is described as model-influential image regions, not as a lesion detector, mass outline, or measured anatomical location.
- Clinical context is described as user-supplied background, not proof of a cause or diagnosis.
- Phrase matching labels a term as mentioned; it does not determine whether a symptom/history is present, absent, current, or historical.
- If Transformers/model loading/inference fails, image analysis continues; deterministic cues may still be reported and `ner_status` is `unavailable`.
- The BioBERT disease-NER model does not extract every clinical concept and its output requires verification.
- This remains a local research prototype, not a clinically validated device. Do not upload real patient identifiers or real patient data.

## Verification performed in this workspace

| Check | Result |
|---|---:|
| BioBERT adapter, deterministic cues, fallback, chunking and API/report integration tests | 7 passed |
| Reporting regression tests | 24 passed |
| Combined selected regression run (`test_backend.py` excluding dependency-bound NIfTI/DICOM cases, `test_reporting.py`, `test_biobert.py`) | 69 passed, 10 deselected |
| Python bytecode compilation (`backend`, `reporting`, `nlp`) | Passed |

The full suite could not be collected because `pytorch_grad_cam` is absent in this environment. The dependency-bound tests also require `nibabel` and `pydicom`, which are not installed in this workspace. `npm ci` did not complete before the environment command timeout, so a Vite production build is not claimed. No real BioBERT checkpoint was downloaded or benchmarked here; the NER integration tests use a deterministic fake pipeline to validate the adapter and report wiring.

## Next validation steps

1. Install all Phase 2 requirements in the project's supported Python environment.
2. Run `python -m pytest` (including real CT/X-ray integration tests when their weights/sample data are available).
3. Run `cd frontend && npm ci && npm run build`.
4. On a network-enabled machine, run one de-identified synthetic clinical note through the actual checkpoint; record cold-load time, warm inference latency, extracted entities and manual entity-level precision/recall against a labelled test set.
5. Validate the UI and generated PDF with and without clinical context.
