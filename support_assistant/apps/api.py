from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel, Field

from .graph import graph

app = FastAPI(title="Zepto Support Assistant", version="1.0.0")


class QuestionRequest(BaseModel):
    query: str = Field(..., min_length=1)


class QuestionResponse(BaseModel):
    answer: str
    sources: list[str]
    confidence: float = Field(ge=0.0, le=1.0)


@app.get("/")
def home():
    return {"message": "Zepto Support Assistant API is running"}


@app.post("/ask", response_model=QuestionResponse)
def ask_question(payload: QuestionRequest):
    result = graph.invoke(
        {
            "question": payload.query,
            "intent": "",
            "context": "",
            "answer": "",
            "sources": [],
            "confidence": 0.0,
        }
    )
    return QuestionResponse(
        answer=result["answer"],
        sources=result["sources"],
        confidence=result["confidence"],
    )
