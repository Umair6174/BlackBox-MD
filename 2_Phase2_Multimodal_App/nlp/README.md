# Biomedical NLP (Phase 2)

BlackboxMD uses `Umesh/biobert-finetuned-ncbi`, a BioBERT checkpoint fine-tuned for disease named-entity recognition (NER) on NCBI disease data. It is loaded lazily only when optional clinical context is submitted. The checkpoint extracts disease mentions; it is not a general clinical-note understanding model.

Explicit cues such as smoking history, symptoms, family history, medication and comorbidity are extracted with deterministic phrase patterns. They are not attributed to BioBERT.

The explanation engine is template/rule based. It reports:
- CNN predicted class and model probability;
- Grad-CAM hotspot location, with a warning that it is not lesion segmentation;
- extracted clinical context mentions, clearly labelled as user-supplied and separate from CNN input.

It does not fuse clinical context into CNN scores, infer a diagnosis, establish causality, or claim a heatmap proves a mass. The original clinical text is processed in memory and is not persisted; extracted entities/cues are included in the report. Do not enter direct identifiers or real patient data.

## Setup

Install Phase 2 requirements. Set `BIOBERT_MODEL_NAME` in `.env` if using a different compatible token-classification checkpoint. The first context-enabled analysis downloads the model from Hugging Face unless it is already cached. Without a working checkpoint or `transformers`, analysis degrades to deterministic context cues and reports `ner_status=unavailable`; image analysis continues.

Default checkpoint: [Umesh/biobert-finetuned-ncbi](https://huggingface.co/Umesh/biobert-finetuned-ncbi). It is disease NER trained on NCBI disease data, not a general 107-category clinical NER model.
