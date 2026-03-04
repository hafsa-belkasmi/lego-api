from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_spare_pieces():
    response = client.get("/spare-pieces")
    assert response.status_code == 200