"""Evidence-grounded, template-only explanation assembly."""
from reporting.report import label, modality_name, pct, region_text

def build_evidence_explanations(analysed: list[dict], numbers: dict, clinical_context: dict) -> list[dict]:
    rows = []
    cues = clinical_context.get("context_cues", [])
    entities = clinical_context.get("entities", [])
    for study in analysed:
        top = study["findings_json"]["findings"][0]
        loc = top.get("evidence", {}).get("location")
        context_items = [c["label"] for c in cues]
        context_items += [f"Disease entity mentioned: {e['text']}" for e in entities]
        rows.append({
            "study_id": study["study_id"],
            "study_number": numbers[study["study_id"]],
            "modality": modality_name(study["modality"]),
            "prediction": label(top["code"]),
            "probability": top["probability"],
            "probability_text": pct(top["probability"]),
            "status": top["status"],
            "visual_evidence": region_text(loc),
            "visual_evidence_note": (
                "Grad-CAM indicates image regions influential to the CNN score; it is not a lesion detector, "
                "mass measurement, or proof of anatomical abnormality."
            ),
            "clinical_context_mentions": context_items,
            "relationship": (
                "The image model prediction and the supplied clinical context are separate evidence streams. "
                "The context was not used by the CNN and does not confirm or cause the prediction."
            ) if context_items else (
                "No clinical context was supplied; this explanation is based on the imaging model output only."
            ),
        })
    return rows
