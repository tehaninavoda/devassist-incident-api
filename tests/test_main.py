from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "DevAssist Incident API is running"}


def test_get_existing_incident():
    response = client.get("/incidents/101")

    assert response.status_code == 200
    assert response.json()["incident_id"] == "101"
    assert response.json()["service"] == "Authentication API"


def test_get_missing_incident():
    response = client.get("/incidents/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Incident 999 was not found."
