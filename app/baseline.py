import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "qwen3:1.7b",
    "prompt": "Что такое пелотон в шоссейном велоспорте? Ответь кратко на русском языке.",
    "stream": False
}

response = requests.post(url, json=data, timeout=120)
response.raise_for_status()

result = response.json()

print(result["response"])