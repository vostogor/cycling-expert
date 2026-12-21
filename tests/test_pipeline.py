import json
import subprocess
import sys

from app.retriever import retrieve


def test_knowledge_base():
    with open("data/knowledge_base_v1.json", encoding="utf-8") as file:
        data = json.load(file)

    assert len(data) == 70


def test_retrieval():
    results = retrieve("Что такое пелотон?")

    assert len(results) > 0
    assert any(item["title"] == "Пелотон" for item in results)


def test_quality_gate_fail(monkeypatch):
    monkeypatch.setenv("QUALITY_THRESHOLD", "0.8")
    monkeypatch.setenv("EVAL_VERSION", "v1")
    monkeypatch.setenv("QUALITY_THRESHOLD", "0.8")
    result = subprocess.run(
        [sys.executable, "eval/calculate_metrics.py"],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1
    assert "Quality Gate: FAIL" in result.stdout


def test_quality_gate_pass(monkeypatch):
    monkeypatch.setenv("QUALITY_THRESHOLD", "0.7")
    monkeypatch.setenv("EVAL_VERSION", "v2")
    monkeypatch.setenv("QUALITY_THRESHOLD", "0.8")
    result = subprocess.run(
        [sys.executable, "eval/calculate_metrics.py"],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert "Quality Gate: PASS" in result.stdout
    