import json
import os
from dotenv import load_dotenv

load_dotenv()

threshold = float(os.getenv("QUALITY_THRESHOLD", "0.8"))

version = os.getenv("EVAL_VERSION", "v2")

with open(f"artifacts/evaluation_scored_{version}.json", encoding="utf-8") as file:
    results = json.load(file)

total = len(results)

baseline_correct = sum(item["baseline_score"] for item in results)
rag_correct = sum(item["rag_score"] for item in results)

baseline_accuracy = baseline_correct / total
rag_accuracy = rag_correct / total

print(f"Количество вопросов: {total}")
print(f"Baseline Accuracy: {baseline_accuracy:.2%}")
print(f"RAG Accuracy: {rag_accuracy:.2%}")
print(f"Порог качества: {threshold:.0%}")

if rag_accuracy >= threshold:
    print("Quality Gate: PASS")
else:
    print("Quality Gate: FAIL")
    raise SystemExit(1)