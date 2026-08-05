from __future__ import annotations

from pathlib import Path

import chromadb

BASE_DIR = Path(__file__).resolve().parents[1]
CHROMA_DIR = BASE_DIR / "chroma_db"
COLLECTION_NAME = "zepto_docs"

client = chromadb.PersistentClient(path=str(CHROMA_DIR))

try:
    collection = client.get_collection(COLLECTION_NAME)
    print(f"Number of documents: {collection.count()}")
except Exception as exc:
    print("Database not ready:", exc)
