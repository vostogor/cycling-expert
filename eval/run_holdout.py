import json

from app.rag import ask_rag
from app.rag_v2 import ask_rag_v2

with open("eval/questions_holdout_v1.json", encoding="utf-8") as file:
    questions = json.load(file)

results = []

for item in questions:
    print("Вопрос:", item["id"], flush=True)

    result = item.copy()
    result["rag_v1_answer"] = ask_rag(item["question"])
    result["rag_v2_answer"] = ask_rag_v2(item["question"])

    results.append(result)

with open("artifacts/holdout_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, ensure_ascii=False, indent=4)

print("Контрольный эксперимент завершён!")