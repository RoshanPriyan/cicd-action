from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_app_health():
    response = client.get("/health")
    assert response.status_code == 200

def test_get_valid_user():
    response = client.get("/user?id=1")
    assert response.status_code == 200
    assert "user-a" in str(response.json())

def test_get_invalid_user():
    response = client.get("/user?id=0")
    assert response.json()["status_code"] == 400
