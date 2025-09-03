from fastapi.testclient import TestClient
from demo.api.main import app

client = TestClient(app)

def test_root():
    resp = client.get("/")
    assert resp.status_code == 200

def test_ask():
    resp = client.post("/ask", json={"question": "What is GenAI?"})
    assert resp.status_code == 200
    assert "answer" in resp.json()
