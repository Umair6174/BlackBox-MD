# BioBERT Integration — Engineering Evaluation

## Scope

This document summarizes the reported evaluation of the BioBERT clinical-text pipeline in BlackboxMD Phase 2. The reported benchmark used 12 synthetic cases. It is a small engineering evaluation intended to reveal implementation behavior and failure modes.

**It is not a clinical study, diagnostic-accuracy study, external validation or evidence of patient benefit.** Synthetic cases do not represent the diversity or ambiguity of real clinical documentation.

## Model and task

- Model identifier: `Umesh/biobert-finetuned-ncbi`
- Task: biomedical entity extraction and clinical-context cue extraction from text.
- Entity scoring: exact-phrase matching against the synthetic reference annotations.
- Context scoring: comparison of extracted context cues with expected synthetic case annotations.

## Reported results

### Biomedical entity extraction

| Metric | Result |
|---|---:|
| True positives | 13 |
| False positives | 10 |
| False negatives | 0 |
| Precision | 56.52% |
| Recall | 100.00% |
| F1 | 72.22% |

High recall in this small synthetic set should not be interpreted as broad coverage. The false-positive count indicates that entity boundaries and filtering need improvement.

### Clinical-context cue extraction

| Metric | Result |
|---|---:|
| True positives | 23 |
| False positives | 0 |
| False negatives | 2 |
| Precision | 100.00% |
| Recall | 92.00% |
| F1 | 95.83% |
| Exact-case accuracy | 83.33% |
| Missing-cue rate | 8.00% |

These results are specific to the tested synthetic examples and annotation rules. They are not estimates of real-world clinical performance.

### Runtime observations

| Measurement | Mean | Median |
|---|---:|---:|
| NER inference latency | 1,406.841 ms | 66.851 ms |
| Rule-based context extraction | 0.014917 ms | 0.014891 ms |

The large difference between mean and median NER latency suggests a skewed distribution, potentially including a cold-start or initialization cost. The mean should not be presented as steady-state latency without repeated warm-up and controlled measurement.

### Manual explanation review

A manual review across 12 synthetic cases reported:
- Relevance: 100%
- Factual consistency: 66.67% (16/24 reviewed checks)

The factual-consistency result is a material limitation. Relevance alone is not sufficient for a safe clinical explanation.

## Known failure modes

The evaluation identified the following issues for further engineering work:

1. Smoking and former-smoking patterns were not consistently detected.
2. Negation was not reliably interpreted.
3. Family-history disease mentions could be incorrectly attributed to the patient.
4. Entity filtering could retain symptoms or incomplete spans as disease entities.

These issues are especially important because biomedical entity recognition alone does not resolve assertion status, temporality or experiencer. A phrase mentioning a disease may describe a family member, a ruled-out condition, a historical event or a differential diagnosis.

## Interpretation

The synthetic benchmark suggests that the current pipeline can identify several expected phrases and context cues in the narrow test set. It also exposes meaningful precision and attribution problems. The current results justify further testing and error analysis, not clinical deployment.

## Recommended next evaluation steps

- Expand the test corpus with independently annotated, de-identified clinical text under appropriate approvals.
- Add explicit labels for negation, temporality, experiencer and family-history attribution.
- Report per-entity-type precision, recall and F1, plus exact-span and relaxed-span scores.
- Separate cold-start, warm-up and steady-state latency; report distributions and sample counts.
- Use patient-level separation where patient-linked data is involved.
- Conduct blinded review by qualified clinical experts before making clinical claims.
- Preserve an immutable evaluation set and document model/tokenizer versions and thresholds.

## Reproducibility

The evaluation bundle and machine-readable results should be stored separately from sensitive data. The latest Phase 2 source archive is expected to provide the executable scripts and test fixtures. Until that source snapshot is added and reviewed, the figures above are reported results rather than independently rerun results from this repository commit.
