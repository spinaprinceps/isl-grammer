from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_ping():
    r = client.get("/ping")
    assert r.status_code == 200

def test_translate():
    r = client.post("/translate", json={"text": "I am going to school"})
    assert r.status_code == 200
    data = r.json()
    assert "output" in data
