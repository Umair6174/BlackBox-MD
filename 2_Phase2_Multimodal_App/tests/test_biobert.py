import json

from fastapi.testclient import TestClient

from backend.main import create_app
from backend.router import ModalityRouter
from backend.store import Store
from nlp.biobert import BioBERTNER, analyse_clinical_context, extract_context_cues
from tests.conftest import fake_predictor, png_bytes


def test_biobert_adapter_normalizes_entities_without_loading_real_checkpoint():
    def factory(model_name):
        assert model_name == "test/biobert"
        return lambda text: [
            {"word": "lung cancer", "entity_group": "DISEASE", "score": 0.91, "start": 12, "end": 22}
        ]

    nlp = BioBERTNER(model_name="test/biobert", pipeline_factory=factory)
    result = analyse_clinical_context("History mentions lung cancer.", nlp)
    assert result["ner_status"] == "available"
    assert result["entities"][0]["text"] == "lung cancer"
    assert result["entities"][0]["label"] == "DISEASE"
    assert result["entities"][0]["source"] == "BioBERT NER"


def test_context_cues_are_explicit_and_deterministic():
    cues = extract_context_cues("Former smoking history, cough and diabetes.")
    codes = {c["code"] for c in cues}
    assert {"smoking_history", "symptoms", "comorbidity"} <= codes


def test_context_without_model_degrades_to_rules_only():
    result = analyse_clinical_context("Smoking history and cough.")
    assert result["status"] == "rules_only"
    assert result["ner_status"] == "unavailable"
    assert result["context_cues"]


def test_analyze_endpoint_connects_biobert_and_gradcam_to_report_without_storing_raw_text(tmp_path):
    def factory(_):
        return lambda text: [
            {"word": "lung cancer", "entity_group": "DISEASE", "score": 0.88, "start": 8, "end": 18}
        ]

    ner = BioBERTNER(model_name="test/biobert", pipeline_factory=factory)
    router = ModalityRouter(overrides={
        "CT": fake_predictor("adenocarcinoma", {"adenocarcinoma": 0.95, "normal": 0.05})
    })
    app = create_app(store=Store(tmp_path / "data"), router=router, frontend_dir=tmp_path / "none", biobert_ner=ner)
    client = TestClient(app)
    uploaded = client.post("/studies", data={"modality": "CT", "patient_ref": "P1"},
                           files={"file": ("scan.png", png_bytes(), "image/png")})
    assert uploaded.status_code == 201
    raw_context = "Patient has lung cancer history and smoking."
    response = client.post("/patients/P1/analyze", json={"clinical_context": raw_context})
    assert response.status_code == 200, response.text
    report = client.get(response.json()["report_url"]).json()
    assert report["clinical_context"]["entities"][0]["text"] == "lung cancer"
    assert report["evidence_explanations"][0]["prediction"] == "Adenocarcinoma"
    assert "upper right" in report["evidence_explanations"][0]["visual_evidence"]
    assert "separate evidence streams" in report["evidence_explanations"][0]["relationship"]
    assert raw_context not in json.dumps(report)
    meta = next((tmp_path / "data" / "studies").glob("*/meta.json")).read_text()
    assert raw_context not in meta


def test_ner_runtime_error_degrades_without_blocking_context_extraction():
    def factory(_):
        def broken(_text):
            raise RuntimeError("checkpoint inference failed")
        return broken

    result = analyse_clinical_context("Smoking history and cough.", BioBERTNER("test", factory))
    assert result["status"] == "rules_only"
    assert result["ner_status"] == "unavailable"
    assert result["context_cues"]


def test_context_length_is_limited():
    from nlp.biobert import MAX_CONTEXT_CHARS
    result = analyse_clinical_context("cough " * 2000)
    assert result["status"] == "rules_only"
    assert MAX_CONTEXT_CHARS == 5000


def test_long_context_is_chunked_and_offsets_are_global():
    seen = []
    def factory(_):
        def run(text):
            seen.append(text)
            return [{"word": "disease", "entity_group": "DISEASE", "score": 0.9, "start": 0, "end": 7}]
        return run

    nlp = BioBERTNER("test", factory)
    entities = nlp.extract(("x " * 1200) + "tail")
    assert len(seen) > 1
    assert entities[1]["start"] > entities[0]["start"]
