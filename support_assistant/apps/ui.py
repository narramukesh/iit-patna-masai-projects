from __future__ import annotations

import time

import requests
import streamlit as st

st.set_page_config(page_title="Zepto Support Assistant", page_icon="🛒")

st.title("🛒 Zepto Support Assistant")
st.write("Ask any question about Zepto policies.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask your question")

if question:
    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.write(question)

    start = time.time()
    try:
        with st.spinner("Searching documents..."):
            response = requests.post(
                "http://127.0.0.1:8000/ask",
                json={"query": question},
                timeout=120,
            )
        elapsed = round(time.time() - start, 2)

        if response.status_code == 200:
            data = response.json()
            answer = data["answer"]
            sources = data["sources"]
            confidence = data["confidence"]
        else:
            answer = f"Error: {response.text}"
            sources = []
            confidence = 0.0
    except Exception as exc:
        elapsed = round(time.time() - start, 2)
        answer = f"Error: {exc}"
        sources = []
        confidence = 0.0

    st.session_state.messages.append({"role": "assistant", "content": answer})

    with st.chat_message("assistant"):
        st.write(answer)
        st.write(f"**Confidence:** {confidence}")
        st.write(f"**Response Time:** {elapsed} seconds")

        if sources:
            st.write("### Sources")
            for source in sources:
                st.write(f"- {source}")
