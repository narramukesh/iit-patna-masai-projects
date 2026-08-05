from __future__ import annotations

import os
from functools import lru_cache

from dotenv import load_dotenv

from .prompt import PROMPT_TEMPLATE

load_dotenv()

MOCK_LLM = os.getenv("MOCK_LLM", "1").strip() != "0"


@lru_cache(maxsize=1)
def _real_client():
    from google import genai
    api_key = os.getenv("GEMINI_API_KEY")
    return genai.Client(api_key=api_key)


def _keyword_policy_answer_snippet(context: str) -> str:
    return context.strip()[:200]


def classify_intent(question: str) -> str:
    q = question.lower()
    keywords = [
        "delivery",
        "return",
        "refund",
        "membership",
        "tracking",
        "cancel",
        "gift card",
        "support hours",
    ]

    if MOCK_LLM:
        return "policy_question" if any(k in q for k in keywords) else "general_question"

    prompt = f"""Classify the question into exactly one label:
policy_question or general_question

Question:
{question}

Return only the label."""

    response = _real_client().models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    text = (response.text or "").strip().lower()
    if "policy_question" in text:
        return "policy_question"
    return "general_question"


def generate_policy_answer(question: str, context: str) -> str:
    if MOCK_LLM:
        if not context.strip():
            return "I could not find that information in the provided documents."
        return f"Based on the retrieved context: {_keyword_policy_answer_snippet(context)}"

    prompt = PROMPT_TEMPLATE.format(context=context, question=question)
    response = _real_client().models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return (response.text or "").strip()


def generate_general_answer(question: str) -> str:
    if MOCK_LLM:
        return "I can only answer questions about Zepto policies right now."

    prompt = f"""You are a Zepto Customer Support Assistant.

The question is not a policy question.

Question:
{question}

Reply in one sentence."""

    response = _real_client().models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return (response.text or "").strip()
