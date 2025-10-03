# app/services/nlp/simplifier.py
from app.services.recommendations.kb_loader import load_kb
from app.services.recommendations.recommender import generate_recommendations
kb = load_kb()  # Load YAML/JSON with lab ranges and advice

def simplify_lab_results(lab_values: dict) -> dict:
    """
    Wrapper: lab_values → structured interpretations + advice
    """
    return generate_recommendations(lab_values)
