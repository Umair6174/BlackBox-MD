# BioBERT Integration — Engineering Evaluation

## Scope and evidence

This document separates the available evidence into two different experiments. They must not be combined into one BioBERT benchmark.

The available evaluation bundle contains 12 synthetic manually annotated cases for the deterministic rule-based clinical-context cue extractor. It does **not** contain a full 12-case benchmark of the BioBERT checkpoint. A separate local inference spot-check was run on one note.

These are engineering checks on synthetic examples, not a clinical study, diagnostic-accuracy study, external validation or evidence of patient benefit.

## Model and task

- Checkpoint: `Umesh/biobert-finetuned-ncbi`
- Intended NLP role: biomedical entity recognition from clinical text.
- Context cues: deterministic rules for selected concepts such as symptoms, smoking/tobacco, family history, medication and comorbidity.
- The NLP output is intended to complement image-derived evidence, not to independently diagnose.

## Experiment A — Rule-based context cues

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

These figures describe the rule-based cue extractor on this small synthetic set. They are not BioBERT entity-recognition metrics and should not be presented as such.

## Experiment B — BioBERT one-note spot-check

One local inference spot-check reported:

| Metric | Result |
|---|---:|
| True positives | 2 |
| False positives | 2 |
| False negatives | 0 |
| Precision | 50.00% |
| Recall | 100.00% |
| F1 | 66.67% |

The reference note contained hypertension and lung cancer as gold disease entities. The model output also included cough and weight, which were counted as false positives for this disease-entity task.

This is a single-note pilot only. It is too small to estimate general performance, and no confidence interval or population-level conclusion is justified.

## Manual explanation review

A manual review of 12 synthetic cases reported:
- Relevance: 24/24 (100%).
- Factual consistency: 16/24 (66.67%).

The factual-consistency result is a significant limitation. Relevance alone is not sufficient for safe clinical explanations.

## Runtime

The evaluation materials report a mean of 0.023697 ms and median of 0.023675 ms for the rule-based cue extractor. This excludes BioBERT/model loading, NER inference, image-model inference and Grad-CAM. It must not be described as end-to-end latency.

No reliable full-pipeline BioBERT latency benchmark is claimed here.

## Known failure modes

1. Smoking and former-smoking patterns were not consistently detected.
2. Negation was not reliably interpreted.
3. Family-history mentions could be incorrectly attributed to the patient.
4. Entity filtering could retain symptoms or incomplete spans as disease entities.

Biomedical entity recognition alone does not resolve assertion status, temporality or experiencer. A disease mention may refer to a relative, a ruled-out condition, a historical event or a differential diagnosis.

## Interpretation

The small synthetic evaluation indicates that the rule-based cue extractor matched most expected cues in the tested cases. The separate BioBERT spot-check demonstrates both successful disease-entity extraction and false positives. The manual review also exposes factual-consistency problems.

These results justify further error analysis and broader evaluation. They do not justify clinical deployment or claims of diagnostic performance.

## Recommended next steps

- Build a larger, independently annotated, de-identified dataset under appropriate approvals.
- Annotate negation, temporality, experiencer and family-history attribution explicitly.
- Report per-entity-type precision, recall and F1, with exact-span and relaxed-span scoring.
- Separate model cold-start, warm-up and steady-state latency with sample counts and distributions.
- Preserve an immutable evaluation set and record model/tokenizer versions and thresholds.
- Obtain qualified clinical review before making clinical claims.

## Reproducibility note

The latest Phase 2 source archive and evaluation scripts should be committed alongside the implementation after review. Until then, the figures above are reported results from the available evaluation materials and local spot-check, not independently rerun results from this repository commit.
