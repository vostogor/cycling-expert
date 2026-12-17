import json
import time

from app.baseline import ask_model
from app.rag import ask_rag


with open("eval/questions_v1.json", encoding="utf-8") as file:
    questions = json.load(file)
    # questions = questions[:2]

results = []

for item in questions:
    question = item["question"]

    print("Вопрос:", item["id"], question)

    start = time.perf_counter()
    baseline_answer = ask_model(question)
    baseline_time = time.perf_counter() - start

    start = time.perf_counter()
    rag_answer = ask_rag(question)
    rag_time = time.perf_counter() - start

    result = {
        "id": item["id"],
        "category": item["category"],
        "question": question,
        "expected_answer": item["expected_answer"],
        "baseline_answer": baseline_answer,
        "baseline_time": round(baseline_time, 2),
        "rag_answer": rag_answer,
        "rag_time": round(rag_time, 2)
    }

    results.append(result)

    with open("artifacts/evaluation_v1.json", "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

    print("Готово:", len(results), "из", len(questions))

print("Эксперимент завершён!")