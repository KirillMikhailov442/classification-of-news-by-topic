import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parents[1] / "backend"
sys.path.insert(0, str(BACKEND_DIR))

from main import app  # noqa: E402
from services.classifier import classifier_service  # noqa: E402
from utils.validation import validate_text  # noqa: E402

client = TestClient(app)

EXAMPLE_NEWS = (
    "The striker scored twice as United won the cup final on Saturday, "
    "securing their first trophy in five years."
)


def test_1_prediction_function_works():
    """Тест 1: функция предсказания загружается и работает
    на небольшом корректном примере."""
    category, confidence, probabilities = classifier_service.predict(
        EXAMPLE_NEWS
    )
    assert category is not None
    assert 0.0 <= confidence <= 1.0
    assert probabilities is not None


def test_2_prediction_response_format():
    """Тест 2: предсказание возвращается в правильном формате:
    тема — строка из известного списка, вероятности — 5 чисел."""
    category, confidence, probabilities = classifier_service.predict(
        EXAMPLE_NEWS
    )
    assert isinstance(category, str)
    assert category in [
        "business", "entertainment", "politics", "sport", "tech"
    ]
    assert isinstance(confidence, float)
    assert set(probabilities.keys()) == {
        "business", "entertainment", "politics", "sport", "tech"
    }
    assert all(isinstance(p, float) for p in probabilities.values())
    assert abs(sum(probabilities.values()) - 1.0) < 0.01


def test_3_web_app_starts():
    """Тест 3: веб-приложение (FastAPI) запускается без ошибок."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

    response = client.post("/predict", json={"text": EXAMPLE_NEWS})
    assert response.status_code == 200
    assert "category" in response.json()


def test_short_text_rejected():
    """Проверка на дурака: короткий текст не доходит до модели."""
    assert validate_text("hello world") is not None
    response = client.post("/predict", json={"text": "hello world"})
    assert response.status_code == 400
