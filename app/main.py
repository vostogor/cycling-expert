from fastapi import FastAPI
from pydantic import BaseModel, Field
from app.rag import ask_rag

app = FastAPI(title="Cycling Expert")


class Question(BaseModel):
    question: str = Field(min_length=1)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(request: Question):
    answer = ask_rag(request.question)

    return {
        "question": request.question,
        "answer": answer,
        "version": "rag"
    }