from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_usage():
    response = client.get("/usage/pieces")
    assert response.status_code == 200