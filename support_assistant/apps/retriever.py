from __future__ import annotations

from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parents[1]
CHROMA_DIR = BASE_DIR / "chroma_db"
COLLECTION_NAME = "zepto_docs"
MODEL_NAME = "all-MiniLM-L6-v2"

_model = SentenceTransformer(MODEL_NAME)
_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
_collection = _client.get_or_create_collection(
    name=COLLECTION_NAME,
    metadata={"hnsw:space": "cosine"},
)


def retrieve_documents(question: str, n_results: int = 3):
    query_embedding = _model.encode(question, normalize_embeddings=True).tolist()

    results = _collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    return documents, metadatas, distances


if __name__ == "__main__":
    while True:
        q = input("\nAsk a question (or type exit): ").strip()
        if q.lower() == "exit":
            break

        docs, metas, dists = retrieve_documents(q)

        print("\nTop Retrieved Documents\n")
        for i, (doc, meta, dist) in enumerate(zip(docs, metas, dists), start=1):
            print("=" * 70)
            print(f"Result {i}")
            print(f"Source : {meta.get('source')}")
            print(f"Doc ID  : {meta.get('doc_id')}")
            print(f"Distance: {dist:.4f}")
            print(doc[:500])
