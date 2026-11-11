import httpx

BASE_URL = "http://localhost:5000"


def test_health_endpoint_integration():
    response = httpx.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_root_endpoint_integration():
    response = httpx.get(f"{BASE_URL}/")
    assert response.status_code == 200
    assert "Personal Finance Tracker" in response.text