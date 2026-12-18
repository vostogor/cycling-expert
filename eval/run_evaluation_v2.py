import json
import time

from app.rag_v2 import ask_rag_v2


with open("artifacts/evaluation_v1.json", encoding="utf-8") as file:
    previous_results = json.load(file)

results = []

for item in previous_results:
    question = item["question"]

    print("Вопрос:", item["id"], question)

    start = time.perf_counter()
    rag_answer = ask_rag_v2(question)
    rag_time = time.perf_counter() - start

    result = item.copy()

    result["rag_answer"] = rag_answer
    result["rag_time"] = round(rag_time, 2)

    results.append(result)

    with open("artifacts/evaluation_v2.json", "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

    print("Готово:", len(results), "из", len(previous_results))

print("Эксперимент № 2 завершён!")