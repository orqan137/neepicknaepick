import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.mark.parametrize("categories", [[], ["vibe", "vibe"]])
def test_create_battle_rejects_invalid_categories(categories):
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/battles",
            json={"group_id": "g", "title": "Battle", "categories": categories},
        )
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "categories"]


def test_create_battle_keeps_default_categories():
    with TestClient(app) as client:
        response = client.post("/api/v1/battles", json={"group_id": "g", "title": "Battle"})
    assert response.status_code == 200
    assert response.json()["categories"] == ["vibe", "value", "usefulness"]
