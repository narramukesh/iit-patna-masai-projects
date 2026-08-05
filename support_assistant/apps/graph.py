from __future__ import annotations

from typing import TypedDict

from langgraph.graph import END, StateGraph

from .llm import classify_intent, generate_general_answer, generate_policy_answer
from .retriever import retrieve_documents


class GraphState(TypedDict):
    question: str
    intent: str
    context: str
    answer: str
    sources: list[str]
    confidence: float


def classify_intent_node(state: GraphState):
    state["intent"] = classify_intent(state["question"])
    return state


def retrieve_and_answer_node(state: GraphState):
    docs, metas, _distances = retrieve_documents(state["question"], n_results=3)
    context = "\n\n".join(docs)
    answer = generate_policy_answer(state["question"], context)
    state["context"] = context
    state["answer"] = answer
    state["sources"] = [m.get("doc_id") or m.get("source") for m in metas]
    state["confidence"] = 1.0
    return state


def direct_answer_node(state: GraphState):
    answer = generate_general_answer(state["question"])
    state["context"] = ""
    state["answer"] = answer
    state["sources"] = []
    state["confidence"] = 1.0
    return state


def route_by_intent(state: GraphState):
    return "retrieve" if state["intent"] == "policy_question" else "direct"


builder = StateGraph(GraphState)
builder.add_node("classify_intent", classify_intent_node)
builder.add_node("retrieve_and_answer", retrieve_and_answer_node)
builder.add_node("direct_answer", direct_answer_node)

builder.set_entry_point("classify_intent")
builder.add_conditional_edges(
    "classify_intent",
    route_by_intent,
    {
        "retrieve": "retrieve_and_answer",
        "direct": "direct_answer",
    },
)
builder.add_edge("retrieve_and_answer", END)
builder.add_edge("direct_answer", END)

graph = builder.compile()
