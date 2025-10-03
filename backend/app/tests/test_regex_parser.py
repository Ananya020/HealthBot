from app.services.nlp.regex_parser import extract_lab_values

def test_extract_glucose_hba1c():
    sample_text = "Glucose: 130 mg/dL\nHbA1c: 6.0%"
    lab_values = extract_lab_values(sample_text)
    assert lab_values["glucose"] == 130
    assert lab_values["hba1c"] == 6.0
