from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Welcome to Page Pulse API!"
    }


def test_valid_url():
    response = client.post(
        "/analyze",
        json={
            "url": "https://github.com"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "page_title" in data

    assert "http_status" in data

    assert data["http_status"] == 200


def test_invalid_url():
    response = client.post(
        "/analyze",
        json={
            "url": "hello"
        }
    )

    assert response.status_code == 400