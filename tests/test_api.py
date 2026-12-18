from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ask(monkeypatch):
    monkeypatch.setattr(
        "app.main.ask_rag",
        lambda question: "Тестовый ответ"
    )

    response = client.post(
        "/ask",
        json={"question": "Что такое пелотон?"}
    )

    assert response.status_code == 200
    assert response.json()["answer"] == "Тестовый ответ"
    assert response.json()["version"] == "rag"


def test_empty_question():
    response = client.post(
        "/ask",
        json={"question": ""}
    )

    assert response.status_code == 422


def test_baseline_version(monkeypatch):
    monkeypatch.setattr("app.main.model_version", "baseline")

    monkeypatch.setattr(
        "app.main.ask_model",
        lambda question: "Тестовый ответ Baseline"
    )

    response = client.post(
        "/ask",
        json={"question": "Что такое пелотон?"}
    )

    assert response.status_code == 200
    assert response.json()["version"] == "baseline"