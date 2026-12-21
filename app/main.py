import os
import time

from fastapi import FastAPI
from pydantic import BaseModel, Field
from app.baseline import ask_model
from app.rag import ask_rag
from app.rag_v2 import ask_rag_v2

app = FastAPI(title="Cycling Expert")

model_version = os.getenv("CYCLING_VERSION", "rag_v2")
latency_threshold = float(os.getenv("LATENCY_THRESHOLD", "15"))

if model_version not in ["baseline", "rag", "rag_v2"]:
    raise ValueError("Неизвестная версия модели")


class Question(BaseModel):
    question: str = Field(min_length=1)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(request: Question):
    start = time.perf_counter()
    status = "error"

    try:
        if model_version == "baseline":
            answer = ask_model(request.question)
        elif model_version == "rag":
            answer = ask_rag(request.question)
        else:
            answer = ask_rag_v2(request.question)
            
        status = "success"

    finally:
        duration = time.perf_counter() - start

        print(
            f"version={model_version} | status={status} | "
            f"response_time={duration:.2f}s",
            flush=True
        )

        if status == "error":
            print("ALERT: Ошибка обработки запроса", flush=True)

        elif duration > latency_threshold:
            print("ALERT: Превышено время ответа", flush=True)

    return {
        "question": request.question,
        "answer": answer,
        "version": model_version
    }