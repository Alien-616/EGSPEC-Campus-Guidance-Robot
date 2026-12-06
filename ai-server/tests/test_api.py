from fastapi.testclient import TestClient

from campus_api.main import app

client = TestClient(app)


def test_health_reports_safe_scaffold():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["robot_control"] == "disabled"


def test_destinations_empty_until_verified():
    response = client.get("/api/v1/destinations")
    assert response.status_code == 200
    assert response.json() == []


def test_status_does_not_claim_live_connection():
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    assert response.json()["system"] == "not_connected"
