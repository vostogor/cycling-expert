from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ask(monkeypatch):
    monkeypatch.setattr("app.main.model_version", "rag_v2")

    monkeypatch.setattr(
        "app.main.ask_rag_v2",
        lambda question: "Тестовый ответ"
    )

    response = client.post(
        "/ask",
        json={"question": "Что такое пелотон?"}
    )

    assert response.status_code == 200
    assert response.json()["answer"] == "Тестовый ответ"
    assert response.json()["version"] == "rag_v2"
    assert response.json()["request_id"]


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

def test_rag_v1_version(monkeypatch):
    monkeypatch.setattr("app.main.model_version", "rag")

    monkeypatch.setattr(
        "app.main.ask_rag",
        lambda question: "Тестовый ответ RAG v1"
    )

    response = client.post(
        "/ask",
        json={"question": "Что такое пелотон?"}
    )

    assert response.status_code == 200
    assert response.json()["answer"] == "Тестовый ответ RAG v1"
    assert response.json()["version"] == "rag"



def test_version(monkeypatch):
    monkeypatch.setattr("app.main.model_version", "rag_v2")

    response = client.get("/version")

    assert response.status_code == 200
    assert response.json() == {"version": "rag_v2"}


def test_long_question():
    response = client.post(
        "/ask",
        json={"question": "а" * 2001}
    )

    assert response.status_code == 422