# BioBERT Integration — Engineering Evaluation

## Scope and evidence

The Phase 2 repository contains a small, manually authored, synthetic evaluation set of **12 clinical-text cases**. The evaluation script scores two separate tasks:

1. Deterministic context-cue category extraction.
2. BioBERT biomedical disease-entity recognition using the configured checkpoint.

These results are engineering checks on synthetic notes. They are not a clinical study, diagnostic-accuracy study, external validation or evidence of patient benefit. The two tasks must not be merged into one benchmark.

The machine-readable source is `2_Phase2_Multimodal_App/evaluation/results/evaluation_results.json`; the input notes and annotations are in `2_Phase2_Multimodal_App/evaluation/dataset/evaluation_dataset.json`.

## Model and task

- Checkpoint: `Umesh/biobert-finetuned-ncbi`
- Intended NLP role: biomedical disease-entity recognition from clinical text.
- Context cues: deterministic rules for selected categories such as symptoms, smoking/tobacco, family history, medication and comorbidity.
- The NLP output is intended to complement image-derived evidence, not independently diagnose.

The evaluation script states that NER metrics are computed only when the actual Transformers checkpoint loads and completes all cases; it does not use a mocked model for NER scoring.

## Experiment A — Deterministic context cues

The 12-case synthetic evaluation reported:

| Metric | Result |
|---|---:|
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

The cue labels are **mention categories only**. They do not score whether a mention is positive or negated, current or historical, about the patient or a relative, or clinically true. Latency is measured by repeating the deterministic cue function 1,000 times per note; it excludes BioBERT, image inference, Grad-CAM, API and report generation.

## Experiment B — BioBERT disease NER

The actual checkpoint completed the 12 synthetic notes. Strict, case-insensitive exact-phrase matching after whitespace normalisation reported:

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

The first-case latency includes model initialisation/loading effects; the mean and median differ substantially. The timing is not a controlled cold-start/warm-start benchmark and should not be treated as a production latency guarantee.

False positives included symptom or non-target spans such as cough, fatigue, weight, wheezing and breathlessness, as well as other extracted phrases. The strict scoring policy treats symptoms as not being gold disease entities. The zero false-negative count is specific to this small synthetic set and must not be generalised.

## Manual explanation review

A manual review of the 12 synthetic cases reported:

| Dimension | Result |
|---|---:|
| Relevance | 24/24 (100%) |
| Factual consistency | 16/24 (66.67%) |

The factual-consistency errors included negated or absent family-history/smoking mentions being represented as positive, and generic family-history cues being rendered as family history relevant to lung cancer. Relevance alone is not sufficient for safe clinical explanations.

## Entity-to-image association

The evaluation marks association as **not measurable**. The implementation places the note's entities/context cues alongside each analysed study; it does not contain a semantic relation model linking a particular entity to a particular CNN class or Grad-CAM region. Do not report an association accuracy or claim that the NLP and image models have learned a fused relationship.

## Known failure modes and limitations

1. Smoking and former-smoking patterns may be missed by deterministic rules.
2. Negation is not reliably interpreted by mention-category cue detection.
3. Family-history mentions can be incorrectly attributed to the patient or over-specifically tied to lung cancer.
4. BioBERT may emit symptoms or incomplete/non-target spans as disease entities.
5. Exact phrase matching is strict and may count legitimate boundary variants as errors.
6. The 12 synthetic notes are not representative of real clinical documentation.
7. No clinical diagnostic accuracy is evaluated.

Biomedical entity recognition alone does not resolve assertion status, temporality or experiencer. A disease mention may refer to a relative, a ruled-out condition, a historical event or a differential diagnosis.

## Interpretation

On this small synthetic set, the deterministic cue extractor achieved 95.83% F1 for mention-category matching, while BioBERT disease NER achieved 72.22% F1 under strict exact-phrase scoring. The manual review found factual-consistency issues despite full relevance scores. The system cannot reliably interpret negation and attribution, and entity-to-image association is not implemented.

These results support further error analysis and broader evaluation. They do not justify clinical deployment or claims of diagnostic performance.

## Reproducibility and source locations

- Adapter: `2_Phase2_Multimodal_App/nlp/biobert.py`
- Evaluation script: `2_Phase2_Multimodal_App/scripts/evaluate_biobert.py`
- Automated tests: `2_Phase2_Multimodal_App/tests/test_biobert.py`
- Manual spot-check utility: `2_Phase2_Multimodal_App/test_biobert_manual.py`
- Synthetic dataset: `2_Phase2_Multimodal_App/evaluation/dataset/evaluation_dataset.json`
- Evaluation output: `2_Phase2_Multimodal_App/evaluation/results/evaluation_results.json`
- Manual explanation review: `2_Phase2_Multimodal_App/evaluation/results/manual_explanation_review.json`
- Implementation report: `2_Phase2_Multimodal_App/docs/biobert_integration_results.md`

Run from `2_Phase2_Multimodal_App/` after installing requirements and enabling network access for the checkpoint if it is not cached:

```powershell
python scripts/evaluate_biobert.py
```

The script writes to `evaluation/results/evaluation_results.json` by default. Use `--skip-ner` only when intentionally evaluating the deterministic cue rules without running the actual NER checkpoint.

The developer also reported local Windows regression runs of 7 BioBERT tests, 24 reporting tests and 48 backend tests passing. These are local software test results, not CI results or clinical evidence.

## Recommended next steps

- Build a larger, independently annotated, de-identified dataset under appropriate approvals.
- Annotate negation, temporality, experiencer and family-history attribution explicitly.
- Report per-entity-type precision, recall and F1, with exact-span and relaxed-span scoring.
- Separate model cold-start, warm-up and steady-state latency with sample counts and distributions.
- Preserve an immutable evaluation set and record model/tokenizer versions and thresholds.
- Obtain qualified clinical review before making clinical claims.
