from __future__ import annotations

from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parents[1]
DOCS_DIR = BASE_DIR / "docs"
CHROMA_DIR = BASE_DIR / "chroma_db"
COLLECTION_NAME = "zepto_docs"

MODEL_NAME = "all-MiniLM-L6-v2"


def build_database() -> None:
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    model = SentenceTransformer(MODEL_NAME)

    files = sorted(p for p in DOCS_DIR.iterdir() if p.suffix == ".txt")

    ids = []
    documents = []
    metadatas = []
    embeddings = []

    for file_path in files:
        text = file_path.read_text(encoding="utf-8").strip()
        doc_id = file_path.stem

        ids.append(doc_id)
        documents.append(text)
        metadatas.append({
            "source": file_path.name,
            "doc_id": doc_id,
        })
        embeddings.append(model.encode(text, normalize_embeddings=True).tolist())

    if ids:
        collection.upsert(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
            embeddings=embeddings,
        )

    print(f"Embedded {len(ids)} documents into ChromaDB at {CHROMA_DIR}")


if __name__ == "__main__":
    build_database()
