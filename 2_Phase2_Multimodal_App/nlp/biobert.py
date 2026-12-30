"""Lazy BioBERT disease NER plus conservative, rule-based clinical-context cues.

BioBERT NER extracts disease mentions from supplied text. It does not interpret
images, diagnose, infer causality, or alter CNN probabilities.
"""
from __future__ import annotations

import os
import re
from typing import Callable

DEFAULT_MODEL = "Umesh/biobert-finetuned-ncbi"
MAX_CONTEXT_CHARS = 5000

CONTEXT_PATTERNS = {
    "smoking_history": (r"\b(smok(?:e|es|ed|ing)|tobacco|cigarette(?:s)?)\b", "Smoking/tobacco term mentioned (polarity not interpreted)"),
    "symptoms": (r"\b(cough|fever|breathlessness|shortness of breath|chest pain|fatigue|weight loss|wheez(?:e|ing)|haemoptysis|hemoptysis)\b", "Symptom term mentioned (polarity not interpreted)"),
    "family_history": (r"\b(family history|mother|father|sibling|brother|sister)\b.{0,60}\b(cancer|lung|heart|cardiac|disease|diabetes)\b", "Family-history term mentioned (polarity not interpreted)"),
    "medication": (r"\b(metformin|insulin|steroid|antibiotic|chemotherapy|inhaler|anticoagulant)\b", "Medication/treatment term mentioned (polarity not interpreted)"),
    "comorbidity": (r"\b(diabetes|hypertension|asthma|copd|tuberculosis|tb|heart failure|coronary artery disease)\b", "Comorbidity term mentioned (polarity not interpreted)"),
}

class BioBERTUnavailable(RuntimeError):
    pass

class BioBERTNER:
    def __init__(self, model_name: str | None = None, pipeline_factory: Callable | None = None):
        self.model_name = model_name or os.getenv("BIOBERT_MODEL_NAME", DEFAULT_MODEL)
        self._factory = pipeline_factory
        self._pipeline = None

    def _load(self):
        if self._pipeline is not None:
            return self._pipeline
        try:
            if self._factory:
                self._pipeline = self._factory(self.model_name)
            else:
                from transformers import pipeline
                import torch
                device = 0 if torch.cuda.is_available() else -1
                self._pipeline = pipeline(
                    "token-classification", model=self.model_name, tokenizer=self.model_name,
                    aggregation_strategy="simple", device=device,
                )
        except Exception as exc:
            raise BioBERTUnavailable(
                "BioBERT disease NER is unavailable. Install NLP dependencies and ensure the checkpoint is cached or downloadable."
            ) from exc
        return self._pipeline

    def extract(self, text: str) -> list[dict]:
        if not text or not text.strip():
            return []
        pipeline = self._load()
        source = text[:MAX_CONTEXT_CHARS]
        entities = []
        # Short overlapping character windows stay below BERT's token limit and preserve offsets.
        start = 0
        while start < len(source):
            end = min(start + 1400, len(source))
            if end < len(source):
                boundary = source.rfind(" ", start, end)
                if boundary > start + 700:
                    end = boundary
            chunk = source[start:end]
            for item in pipeline(chunk) or []:
                word = str(item.get("word", "")).strip()
                label = str(item.get("entity_group") or item.get("entity") or "UNKNOWN").replace("B-", "").replace("I-", "")
                if word:
                    local_start, local_end = item.get("start"), item.get("end")
                    entities.append({
                        "text": word, "label": label, "score": round(float(item.get("score", 0.0)), 4),
                        "start": start + local_start if isinstance(local_start, int) else None,
                        "end": start + local_end if isinstance(local_end, int) else None,
                        "source": "BioBERT NER",
                    })
            start = end
        return entities

def extract_context_cues(text: str) -> list[dict]:
    if not text:
        return []
    found = []
    lowered = text[:MAX_CONTEXT_CHARS].lower()
    for code, (pattern, label) in CONTEXT_PATTERNS.items():
        matches = list(re.finditer(pattern, lowered, flags=re.IGNORECASE))
        if matches:
            found.append({"code": code, "label": label, "mentions": sorted({m.group(0) for m in matches})})
    return found

def analyse_clinical_context(text: str | None, ner: BioBERTNER | None = None) -> dict:
    clean = (text or "").strip()[:MAX_CONTEXT_CHARS]
    if not clean:
        return {"status": "not_provided", "ner_status": "not_run", "model": None,
                "entities": [], "context_cues": [], "note": None}
    entities, nlp_status = [], "unavailable"
    if ner is not None:
        try:
            entities = ner.extract(clean)
            nlp_status = "available"
        except Exception:
            # NLP is an optional enrichment path; a checkpoint/inference failure must not block imaging analysis.
            nlp_status = "unavailable"
    return {
        "status": "processed" if nlp_status == "available" else "rules_only",
        "ner_status": nlp_status,
        "model": ner.model_name if ner and nlp_status == "available" else None,
        "entities": entities,
        "context_cues": extract_context_cues(clean),
        "note": "Clinical context is user-supplied background, not an input to the imaging CNN. "
                "Entity extraction may be incomplete; clinician verification is required.",
    }
