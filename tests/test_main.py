from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_countries_endpoint():
    response = client.get("/countries")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_countries_filtering():
    response = client.get("/countries?min_population=60")
    assert response.status_code == 200
    for country in response.json():
        assert country["population_millions"] >= 60
