# app/services/nlp/regex_parser.py
import re

LAB_PATTERNS = {
    "glucose": r"(?:glucose|blood sugar)\s*[:=]?\s*(\d{2,3})",
    "hba1c": r"(?:hba1c|hb a1c)\s*[:=]?\s*(\d+(\.\d+)?)%",
    "cholesterol": r"(?:cholesterol)\s*[:=]?\s*(\d{2,3})",
}

def extract_with_regex(text: str) -> dict:
    values = {}
    for lab, pattern in LAB_PATTERNS.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            values[lab] = float(match.group(1))
    return values
