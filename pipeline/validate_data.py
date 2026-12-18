import json

with open("data/knowledge_base_v1.json", encoding="utf-8") as file:
    knowledge_base = json.load(file)

with open("eval/questions_v1.json", encoding="utf-8") as file:
    questions = json.load(file)

with open("artifacts/evaluation_scored_v1.json", encoding="utf-8") as file:
    results = json.load(file)

if not knowledge_base:
    raise ValueError("База знаний пуста")

if len(questions) != 30:
    raise ValueError("Некорректное количество вопросов")

if len(results) != len(questions):
    raise ValueError("Количество оценок не совпадает с количеством вопросов")

for item in results:
    if item["baseline_score"] not in [0, 1]:
        raise ValueError("Некорректная оценка Baseline")

    if item["rag_score"] not in [0, 1]:
        raise ValueError("Некорректная оценка RAG")

print(f"Записей в базе знаний: {len(knowledge_base)}")
print(f"Тестовых вопросов: {len(questions)}")
print(f"Оценённых ответов для каждой версии: {len(results)}")
print("Проверка данных: PASS")