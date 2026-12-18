from pathlib import Path
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_knowledge_base():
    path = Path(__file__).resolve().parent.parent / "data/knowledge_base_v1.json"

    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    return data


def retrieve(question, top_k=3):
    knowledge_base = load_knowledge_base()

    documents = []

    for item in knowledge_base:
        document = (
            item["title"] + " " +
            item["text"] + " " +
            " ".join(item["keywords"])
        )

        documents.append(document)

    vectorizer = TfidfVectorizer()

    document_vectors = vectorizer.fit_transform(documents)
    question_vector = vectorizer.transform([question])

    scores = cosine_similarity(
        question_vector, document_vectors
    )[0]

    indices = scores.argsort()[::-1][:top_k]

    results = []

    for index in indices:
        if scores[index] > 0:
            results.append(knowledge_base[index])

    return results


if __name__ == "__main__":
    question = input("Задайте вопрос о велоспорте: ")

    results = retrieve(question)

    for item in results:
        print(item["title"])
        print(item["text"])
        print()