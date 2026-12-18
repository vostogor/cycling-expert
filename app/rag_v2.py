from app.baseline import ask_model
from app.retriever import retrieve


def ask_rag_v2(question):
    results = retrieve(question)

    context = ""

    for item in results:
        context += item["title"] + ": " + item["text"] + "\n"

    prompt = (
        "Ответь на вопрос строго по предоставленной информации.\n"
        "Используй только сведения из базы знаний.\n"
        "Отвечай на русском языке одним или двумя предложениями.\n"
        "Не добавляй предположения и лишние объяснения.\n"
        "Не изменяй факты, даты и названия.\n"
        "Если ответа нет в информации, скажи: "
        "В базе знаний недостаточно информации.\n\n"
        f"Информация:\n{context}\n\n"
        f"Вопрос: {question}"
    )

    return ask_model(prompt)


if __name__ == "__main__":
    question = input("Задайте вопрос о велоспорте: ")
    answer = ask_rag_v2(question)
    print(answer)