
from nlp.biobert import BioBERTNER, analyse_clinical_context

clinical_note = """
The patient has a history of smoking.
Persistent cough and weight loss were reported.
Previous medical history includes hypertension.
The patient has a family history of lung cancer.
"""

print("Loading BioBERT...")

ner = BioBERTNER()

result = analyse_clinical_context(
    clinical_note,
    ner
)

print("\n========== BIOBERT RESULTS ==========")

print("Status:", result["status"])
print("NER Status:", result["ner_status"])
print("Model:", result["model"])

print("\nDisease Entities:")

for entity in result["entities"]:
    print(
        entity["text"],
        "|",
        entity["label"],
        "|",
        entity["score"]
    )

print("\nClinical Context Cues:")

for cue in result["context_cues"]:
    print(cue["label"], cue["mentions"])

print("\n====================================")
