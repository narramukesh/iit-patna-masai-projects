# 🛒 Zepto Support Assistant (Module 3)

## Overview

This project is a Retrieval-Augmented Generation (RAG) based Zepto Support Assistant built using FastAPI, LangGraph, ChromaDB, and Sentence Transformers.

It answers customer queries related to Zepto policies by retrieving relevant information from a document corpus and generating grounded responses.

The project runs completely offline using the default **MOCK_LLM** mode, so no API key or internet connection is required for grading.

---

# Technologies Used

- Python 3.13
- FastAPI
- LangGraph
- ChromaDB
- Sentence Transformers (all-MiniLM-L6-v2)
- Streamlit
- Pydantic
- Uvicorn

---

# Project Structure

```
support_assistant/
│
├── apps/
│   ├── api.py
│   ├── embeddings.py
│   ├── retriever.py
│   ├── graph.py
│   ├── llm.py
│   ├── prompt.py
│   └── ui.py
│
├── docs/
│   ├── doc_01.txt
│   ├── doc_02.txt
│   ├── doc_03.txt
│   ├── doc_04.txt
│   ├── doc_05.txt
│   ├── doc_06.txt
│   ├── doc_07.txt
│   └── doc_08.txt
│
├── chroma_db/
│
├── Dockerfile
├── requirements.txt
├── main.py
└── README.md
```

---

# RAG Pipeline Architecture

The application follows the Retrieval-Augmented Generation (RAG) pipeline.

## 1. Ingestion

The Zepto policy documents located inside the **docs/** folder are loaded.

Each document is treated as a chunk and assigned a document ID.

Handled by:

- embeddings.py

---

## 2. Embedding

Each document is converted into vector embeddings using:

Sentence Transformer

```
all-MiniLM-L6-v2
```

The embeddings are stored in ChromaDB.

Handled by:

- embeddings.py

---

## 3. Retrieval

When a user asks a policy question,

- the query is embedded
- cosine similarity search is performed
- top 3 relevant documents are retrieved

Handled by:

- retriever.py

---

## 4. Generation

LangGraph routes the request.

There are three nodes:

- classify_intent
- retrieve_and_answer
- direct_answer

For policy questions:

```
retrieve_and_answer
```

retrieves the top documents and returns:

```
Based on the retrieved context...
```

For non-policy questions:

```
direct_answer
```

returns

```
I can only answer questions about Zepto policies right now.
```

Handled by:

- graph.py

---

# LangGraph Flow

```
User Query
      │
      ▼
classify_intent
      │
 ┌────┴─────┐
 ▼          ▼
retrieve   direct_answer
_and_answer
      │
      ▼
 JSON Response
```

---

# MOCK_LLM Behaviour

Default:

```
MOCK_LLM=1
```

No LLM API is used.

Intent classification uses keyword matching.

Answer generation returns deterministic mock responses.

Optional:

```
MOCK_LLM=0
```

A real LLM API can be connected.

This path is optional and was not required for grading.

---

# API Endpoint

POST

```
/ask
```

Request

```json
{
    "query":"What is the return policy?"
}
```

Example Response

```json
{
    "answer":"Based on the retrieved context: Returns & Refunds...",
    "sources":[
        "doc_02",
        "doc_05",
        "doc_06"
    ],
    "confidence":1.0
}
```

---

# Example 1 (Policy Question)

Input

```
What is the delivery policy?
```

Output

```json
{
    "answer":"Based on the retrieved context: Zepto delivers grocery and household essentials...",
    "sources":[
        "doc_01"
    ],
    "confidence":1.0
}
```

---

# Example 2 (General Question)

Input

```
Who is the Prime Minister of India?
```

Output

```json
{
    "answer":"I can only answer questions about Zepto policies right now.",
    "sources":[],
    "confidence":1.0
}
```

---

# Running the Project

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Generate Embeddings

```bash
python apps/embeddings.py
```

---

## Start FastAPI

```bash
uvicorn apps.api:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

## Run Streamlit

```bash
streamlit run apps/ui.py
```

---

# Docker

Build

```bash
docker build -t zepto-support .
```

Run

```bash
docker run -p 7860:7860 zepto-support
```

---

# Output Schema

The API returns a validated JSON response using Pydantic.

```json
{
    "answer":"string",
    "sources":[
        "doc_01",
        "doc_02"
    ],
    "confidence":1.0
}
```

---

# Features

- Offline RAG pipeline
- ChromaDB vector search
- Sentence Transformer embeddings
- LangGraph workflow
- FastAPI REST API
- Streamlit User Interface
- Structured JSON responses
- Docker support
- MOCK_LLM support
- Retrieval-based policy answering

---

# Conclusion

This project successfully implements a Retrieval-Augmented Generation (RAG) based Zepto Support Assistant. It retrieves relevant policy documents using ChromaDB and Sentence Transformers, routes requests using LangGraph, and serves responses through a FastAPI API with a Streamlit frontend. The application works entirely offline in MOCK_LLM mode while maintaining a structured and extensible architecture.