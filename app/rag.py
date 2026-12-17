from app.baseline import ask_model
from app.retriever import retrieve


def ask_rag(question):
    results = retrieve(question)

    context = ""

    for item in results:
        context += item["title"] + ": " + item["text"] + "\n"

    prompt = (
        "Используй информацию из базы знаний для ответа.\n"
        "Если информации недостаточно, сообщи об этом.\n\n"
        f"Информация:\n{context}\n"
        f"Вопрос: {question}"
    )

    answer = ask_model(prompt)

    return answer


if __name__ == "__main__":
    question = input("Задайте вопрос о велоспорте: ")
    answer = ask_rag(question)
    print(answer)