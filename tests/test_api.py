from pathlib import Path
import sys

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.main import app


client = TestClient(app)


def assert_prediction_response(payload: dict) -> None:
    assert isinstance(payload["label"], str)
    assert payload["label"] in ["positive", "neutral", "negative"]
    assert isinstance(payload["confidence"], float)
    assert 0.0 <= payload["confidence"] <= 1.0


def test_predict_positive_input() -> None:
    response = client.post("/predict", json={"text": "I absolutely loved this product."})

    assert response.status_code == 200
    assert_prediction_response(response.json())


def test_predict_negative_input() -> None:
    response = client.post("/predict", json={"text": "This was a terrible experience."})

    assert response.status_code == 200
    assert_prediction_response(response.json())


def test_predict_ambiguous_input() -> None:
    response = client.post("/predict", json={"text": "It was fine, I guess."})

    assert response.status_code == 200
    assert_prediction_response(response.json())


def test_health_check() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_empty_string_validation() -> None:
    response = client.post("/predict", json={"text": ""})

    assert response.status_code == 422
