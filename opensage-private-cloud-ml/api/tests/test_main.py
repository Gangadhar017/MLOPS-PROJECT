from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200

def test_predict():
    response = client.post("/predict", json={"text": "This is awesome!"})
    assert response.status_code == 200
    assert "label" in response.json()
