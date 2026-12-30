# Phase 2 BioBERT integration — implementation and evaluation

**Implementation status:** BioBERT disease-NER adapter and deterministic context-cue extraction are integrated. The actual configured checkpoint completed the committed 12-case synthetic evaluation. This is a small engineering evaluation, not a clinical benchmark. A frontend production build is not claimed by this report.

## Model selection

Phase 2 uses [`Umesh/biobert-finetuned-ncbi`](https://huggingface.co/Umesh/biobert-finetuned-ncbi), a BioBERT checkpoint fine-tuned for disease NER on the NCBI Disease corpus. The checkpoint extracts disease mentions; it is not a generic clinical-note generator or a general clinical understanding model.

Deterministic patterns separately detect selected mentions of smoking/tobacco, symptoms, family history, medication and comorbidity. These cue categories are not attributed to BioBERT.

The model card reports upstream evaluation-set precision 0.8193, recall 0.8640, F1 0.8411 and accuracy 0.9856. These are upstream model-card results, **not independently reproduced as the BlackboxMD evaluation** and not expected performance guarantees for this application.

## Data flow

1. The frontend optionally submits up to 5,000 characters of clinical context with `POST /patients/{patient_ref}/analyze`. Use only synthetic or properly de-identified text and pseudonymous references.
2. The backend lazily loads the configured BioBERT token-classification pipeline only when context is provided.
3. BioBERT extracts disease entities. Deterministic patterns separately extract limited context cues.
4. The explanation/reporting path combines CNN class/probability/status, available Grad-CAM metadata and extracted context into structured report fields.
5. JSON/text/PDF reports display image-derived and text-derived evidence separately. Clinical text is not sent into the CNN and does not change CNN probabilities.
6. The original note is not persisted verbatim. Extracted entity strings and cues are retained in the report; these remain health-related data and must be handled accordingly.

## Guardrails

- Grad-CAM is described as model-influential image regions, not a lesion detector, mass outline or measured anatomical location.
- Clinical context is described as user-supplied background, not proof of a cause or diagnosis.
- Phrase matching labels a term as mentioned; it does not determine whether a symptom/history is present, absent, current, historical or patient-attributed.
- If Transformers/model loading/inference fails, image analysis continues; deterministic cues may still be reported and `ner_status` is `unavailable`.
- The BioBERT disease-NER model does not extract every clinical concept and its output requires verification.
- This remains a local research prototype, not a clinically validated device. Do not upload real patient identifiers or real patient data.

## Evaluation dataset and method

The checked-in dataset contains 12 manually authored synthetic notes. It has two separately scored tasks:

- Context cues: deterministic category matching against mention-level labels.
- BioBERT disease NER: actual checkpoint output scored by case-insensitive exact phrase match after whitespace normalisation. The evaluation script does not use a mocked NER model for this scoring.

Run the evaluation from the Phase 2 project root:

```powershell
python scripts/evaluate_biobert.py
```

The default output is `evaluation/results/evaluation_results.json`. The script's `--skip-ner` option intentionally skips the checkpoint evaluation and must not be used when reporting NER metrics.

## Results

### Deterministic context cues

| Metric | Result |
|---|---:|
| Cases | 12 |
| True positives | 23 |
| False positives | 0 |
| False negatives | 2 |
| Precision | 100.00% |
| Recall | 92.00% |
| F1 | 95.83% |
| Exact-case accuracy | 83.33% (10/12) |
| Missing-context rate | 8.00% |
| Mean rule-only latency | 0.014917 ms |
| Median rule-only latency | 0.014891 ms |

These scores measure mention-category detection only. They do not evaluate polarity, temporality, subject attribution or clinical truth. Rule-only latency excludes BioBERT, image inference, Grad-CAM, API and report generation.

### BioBERT disease NER

| Metric | Result |
|---|---:|
| Cases | 12 |
| True positives | 13 |
| False positives | 10 |
| False negatives | 0 |
| Precision | 56.52% |
| Recall | 100.00% |
| F1 | 72.22% |
| Mean per-case latency | 1,406.841 ms |
| Median per-case latency | 66.851 ms |

The first case includes model initialisation/loading effects, which explains the large difference between mean and median. This is not a controlled latency benchmark. False positives included symptom or non-target spans such as cough, fatigue, weight, wheezing and breathlessness. The zero false-negative count is limited to these 12 synthetic notes.

### Manual explanation review

| Dimension | Result |
|---|---:|
| Relevance | 24/24 (100%) |
| Factual consistency | 16/24 (66.67%) |

The review identified errors where negated/absent family-history or smoking mentions were represented as positive, and generic family history was rendered as specifically relevant to lung cancer.

### Entity-to-image association

Not measurable. The current implementation places clinical entities/cues alongside each analysed study; it does not implement a semantic relation model that links a specific entity to a CNN class or Grad-CAM region. No association accuracy is reported.

## Verification performed

| Check | Result |
|---|---:|
| BioBERT adapter, deterministic cues, fallback, chunking and API/report integration tests | 7 passed |
| Reporting regression tests | 24 passed |
| Backend regression tests | 48 passed |
| **Reported selected-suite total** | **79 passed** |

These were reported local Windows test runs. They are not a claim that GitHub Actions ran or that all tests were reproduced in a clean environment. The frontend production build is not claimed here.

## Limitations

- Synthetic, small, manually annotated engineering dataset; not a representative clinical corpus.
- Cue scores measure mention-category matching only, not polarity, temporality, subject attribution or clinical truth.
- Strict exact phrase matching may count legitimate boundary variants as errors.
- BioBERT may label symptoms or incomplete spans as disease entities.
- The manual review shows factual-consistency problems, particularly around negation and family-history attribution.
- No XAI-to-lesion ground truth or entity-to-image relation model exists.
- No clinical diagnostic accuracy is evaluated.

## Next validation steps

1. Build a larger, independently annotated, de-identified dataset under appropriate approvals.
2. Annotate negation, temporality, experiencer and family-history attribution explicitly.
3. Report per-entity-type precision, recall and F1, with exact-span and relaxed-span scoring.
4. Separate cold-start, warm-up and steady-state latency with sample counts and distributions.
5. Preserve an immutable evaluation set and record model/tokenizer versions and thresholds.
6. Validate the UI and generated PDF with and without clinical context.
7. Obtain qualified clinical review before making clinical claims.
