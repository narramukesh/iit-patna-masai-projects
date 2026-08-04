# Zepto Support Assistant (RAG)

## Project Overview

This project is a Retrieval-Augmented Generation (RAG) based customer support assistant developed as part of the Masai AI Engineering assignment.

The assistant retrieves relevant Zepto policy documents using semantic search and ChromaDB. The retrieved documents are later used by a language model to generate accurate responses.

---

## Features Completed

- Document ingestion
- ChromaDB vector database
- Sentence Transformer embeddings
- Semantic document retrieval
- Top-3 relevant document search

---

## Technologies Used

- Python
- ChromaDB
- Sentence Transformers
- LangGraph (Upcoming)
- FastAPI (Upcoming)
- Docker (Upcoming)

---

## Project Structure

```
support_assistant/
│
├── apps/
│   ├── embeddings.py
│   ├── retriever.py
│   └── test_db.py
│
├── chroma_db/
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
├── requirements.txt
├── Dockerfile
├── main.py
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Generate Embeddings

Run

```bash
python support_assistant/apps/embeddings.py
```

Expected Output

```
All documents embedded and stored successfully!
```

---

## Test Database

Run

```bash
python support_assistant/apps/test_db.py
```

Expected Output

```
Number of documents: 8
```

---

## Retrieve Documents

Run

```bash
python support_assistant/apps/retriever.py
```

Example Query

```
What is the refund policy?
```

The application retrieves the three most relevant policy documents using semantic similarity.

---

## Current Progress

Completed

- Project setup
- Document corpus
- Embedding generation
- ChromaDB integration
- Semantic retrieval

Upcoming

- LangGraph workflow
- Prompt engineering
- MOCK LLM
- FastAPI
- Docker deployment
- Final API

---

## Author

Narra Mukesh
