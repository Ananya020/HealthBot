import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_analyze_endpoint(auth_token):
    # You can implement a fixture for JWT auth_token
    headers = {"Authorization": f"Bearer {auth_token}"}
    data = {"file": ("report.pdf", b"Glucose: 135\nHbA1c: 6.8")}
    response = client.post("/reports/analyze", files=data, headers=headers)
    assert response.status_code == 200
    json_data = response.json()
    assert "lab_values" in json_data
    assert "interpretations" in json_data
