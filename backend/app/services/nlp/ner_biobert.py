# app/services/nlp/ner_biobert.py
from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline

# Load BioBERT model (token classification)
MODEL_NAME = "dmis-lab/biobert-base-cased-v1.1"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForTokenClassification.from_pretrained(MODEL_NAME)

# Create NER pipeline
ner_pipeline = pipeline("ner", model=model, tokenizer=tokenizer, aggregation_strategy="simple")

def extract_with_biobert(text: str) -> dict:
    """
    Extract lab names and values using BioBERT NER.
    Returns dict: {lab_name: value}
    """
    entities = ner_pipeline(text)
    labs = {}
    for ent in entities:
        label = ent['entity_group'].lower()
        value_text = ent['word'].replace("%", "")
        try:
            value = float(value_text)
        except ValueError:
            continue
        labs[label] = value
    return labs
