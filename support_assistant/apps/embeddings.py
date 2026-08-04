import os
from sentence_transformers import SentenceTransformer
import chromadb

os.listdir("support_assistant/docs")

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="support_assistant/chroma_db")

collection = client.get_or_create_collection("Zepto_Docs")

documents = []

for file_name in sorted(os.listdir("support_assistant/docs")):

    file_path = os.path.join(
        "support_assistant",
        "docs",
        file_name
    )
    print("Processing file:", file_path)
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    print("Text length:", len(text))
    documents.append({
        "id": file_name,
        "text": text
    })
    print("Number of documents:", len(documents))
for document in documents:
    print("Embedding document:", document["id"])
    embedding = model.encode(document["text"]).tolist()
    collection.add(
        documents=[document["text"]],
        metadatas=[{"source": document["id"]}],
        ids=[document["id"]],
        embeddings=[embedding]
    )
    
    
print("All documents embedded and stored successfully!")