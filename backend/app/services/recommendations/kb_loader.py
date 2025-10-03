import yaml
import os

def load_kb() -> dict:
    kb_file = os.path.join(os.path.dirname(__file__), "..", "..", "kb", "labs.yaml")
    with open(kb_file, "r") as f:
        return yaml.safe_load(f)

def load_all_kb_texts() -> dict:
    return load_kb()
