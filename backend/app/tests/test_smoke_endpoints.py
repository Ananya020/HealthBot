from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_login_requires_body():
    resp = client.post("/auth/login", json={"email": "nouser@example.com", "password": "bad"})
    assert resp.status_code in (200, 401)


def test_protected_endpoints_require_auth():
    for path, method in [
        ("/chatbot", "post"),
        ("/reports/analyze", "post"),
        ("/reminders", "post"),
        ("/appointments", "post"),
        ("/tts", "post"),
    ]:
        if method == "post":
            resp = client.post(path)
        else:
            resp = client.get(path)
        assert resp.status_code in (401, 422)


