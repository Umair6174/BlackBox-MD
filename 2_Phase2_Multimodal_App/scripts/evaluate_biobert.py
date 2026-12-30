#!/usr/bin/env python
"""Reproducible evaluation for BlackboxMD Phase 2 BioBERT integration.

Run from the Phase 2 project root:
    python scripts/evaluate_biobert.py
Optional:
    python scripts/evaluate_biobert.py --skip-ner
    python scripts/evaluate_biobert.py --dataset evaluation/dataset/evaluation_dataset.json

Context-cue metrics are computed from the checked-in deterministic rules.
BioBERT entity metrics are computed only if the real Transformers checkpoint can load.
No mocked model is used for NER scoring.
"""
from __future__ import annotations
import argparse, json, re, statistics, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from nlp.biobert import BioBERTNER, extract_context_cues

def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip().lower())

def prf(tp: int, fp: int, fn: int) -> dict:
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f = 2*p*r/(p+r) if p+r else 0.0
    return {"precision": round(p, 6), "recall": round(r, 6), "f1": round(f, 6),
            "tp": tp, "fp": fp, "fn": fn}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default=str(ROOT / "evaluation" / "dataset" / "evaluation_dataset.json"))
    ap.add_argument("--output", default=str(ROOT / "evaluation" / "results" / "evaluation_results.json"))
    ap.add_argument("--skip-ner", action="store_true")
    args = ap.parse_args()
    data = json.loads(Path(args.dataset).read_text(encoding="utf-8"))
    cases = data["cases"]

    cue_rows, tp, fp, fn = [], 0, 0, 0
    exact_cases = 0
    total_gold_cues = 0
    cue_ms = []
    for c in cases:
        predicted = sorted({x["code"] for x in extract_context_cues(c["note"])})
        # Repeat the deterministic regex operation to reduce timer-resolution noise.
        t0 = time.perf_counter()
        for _ in range(1000):
            extract_context_cues(c["note"])
        elapsed = (time.perf_counter() - t0) * 1000 / 1000
        cue_ms.append(elapsed)
        gold = sorted(set(c["gold_context_cues"]))
        g, p = set(gold), set(predicted)
        a, b, d = len(g & p), len(p - g), len(g - p)
        tp += a; fp += b; fn += d; total_gold_cues += len(g)
        exact_cases += int(g == p)
        cue_rows.append({"case_id": c["case_id"], "gold": gold, "predicted": predicted,
                         "tp": a, "fp": b, "fn": d, "exact_match": g == p,
                         "latency_ms": round(elapsed, 6)})

    cue_result = prf(tp, fp, fn)
    cue_result.update({
        "case_exact_match_accuracy": round(exact_cases / len(cases), 6),
        "missing_context_rate": round(fn / total_gold_cues, 6) if total_gold_cues else 0.0,
        "cases": len(cases), "gold_cue_instances": total_gold_cues,
        "mean_rule_only_latency_ms": round(statistics.mean(cue_ms), 6),
        "median_rule_only_latency_ms": round(statistics.median(cue_ms), 6),
        "scope_note": "Mention-category matching only; does not score polarity, temporality, subject attribution or clinical truth."
    })

    ner_result = {"status": "not_run", "reason": "NER evaluation skipped by option."}
    if not args.skip_ner:
        try:
            ner = BioBERTNER()
            entity_rows, etp, efp, efn = [], 0, 0, 0
            latencies = []
            for c in cases:
                t0 = time.perf_counter()
                output = ner.extract(c["note"])
                latencies.append((time.perf_counter() - t0) * 1000)
                predicted = {norm(x["text"]) for x in output if str(x.get("label","")).upper() in {"DISEASE","DISEASES"}}
                gold = {norm(x) for x in c["gold_disease_entities"]}
                a, b, d = len(gold & predicted), len(predicted - gold), len(gold - predicted)
                etp += a; efp += b; efn += d
                entity_rows.append({"case_id": c["case_id"], "gold": sorted(gold),
                                    "predicted": sorted(predicted), "tp": a, "fp": b, "fn": d})
            ner_result = prf(etp, efp, efn)
            ner_result.update({"status":"completed", "cases":len(cases),
                               "mean_case_latency_ms":round(statistics.mean(latencies), 3),
                               "median_case_latency_ms":round(statistics.median(latencies), 3),
                               "matching":"case-insensitive exact phrase match after whitespace normalization",
                               "per_case":entity_rows})
        except Exception as exc:
            ner_result = {"status":"not_run", "reason":f"{type(exc).__name__}: {exc}",
                          "note":"No entity metrics are reported unless the actual checkpoint completes all cases."}

    result = {
        "dataset": data["dataset_name"], "dataset_version": data["version"],
        "context_cue_evaluation": cue_result, "context_per_case": cue_rows,
        "biobert_disease_ner_evaluation": ner_result,
        "association_evaluation": {
            "status":"not_measurable",
            "reason":"The implementation juxtaposes all note entities/context cues with each analysed study; it has no semantic relation model linking a particular entity to a particular Grad-CAM region or CNN class. Do not report an association accuracy."
        },
        "limitations":[
            "Synthetic, small, manually annotated engineering dataset; not a representative clinical corpus.",
            "Cue scores measure mention-category detection only, not polarity, temporality, subject attribution or clinical truth.",
            "Exact phrase matching is strict and may count legitimate boundary variants as errors.",
            "Grad-CAM is not a lesion detector; no XAI-to-lesion ground truth is included.",
            "No clinical diagnostic accuracy is evaluated."
        ]
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps({
        "context_cue_evaluation": cue_result,
        "biobert_disease_ner_evaluation": ner_result,
        "output": str(output)
    }, indent=2))

if __name__ == "__main__":
    main()
