import requests
import os
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434") + "/api/generate"
model = os.getenv("OLLAMA_MODEL", "qwen3:1.7b")
temperature = float(os.getenv("TEMPERATURE", "0.0"))

system_prompt = (
    "Ты Cycling Expert — помощник по шоссейному велоспорту. "
    "Отвечай кратко, точно и на русском языке. "
    "Не выдумывай факты. "
    "Если не знаешь ответа, сообщи об этом."
)


def ask_model(question):
    data = {
        "model": model,
        "system": system_prompt,
        "prompt": question,
        "stream": False,
        "options": {
            "temperature": temperature
        }
    }

    response = requests.post(url, json=data, timeout=120)
    response.raise_for_status()

    result = response.json()

    return result["response"]


if __name__ == "__main__":
    question = input("Задайте вопрос о велоспорте: ")
    answer = ask_model(question)
    print(answer)