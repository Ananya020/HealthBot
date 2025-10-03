# app/services/recommendations/kb_loader.py
import yaml
import os

def load_kb() -> dict:
    kb_file = os.path.join(os.path.dirname(__file__), "..", "..", "kb", "labs.yaml")
    with open(kb_file, "r") as f:
        return yaml.safe_load(f)
    return kb