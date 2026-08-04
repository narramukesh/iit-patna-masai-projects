import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="support_assistant/chroma_db")

collection = client.get_collection("Zepto_Docs")

query = input("Enter your query: ")

query_embedding = model.encode(query).tolist()

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

print("\nTop 3 Retrieved Documents\n")

documents = results["documents"][0]
metadatas = results["metadatas"][0]
distances = results["distances"][0]

for i in range(len(documents)):
    print(f"Result {i+1}")
    print(f"Source : {metadatas[i]['source']}")
    print(f"Distance : {distances[i]:.4f}")
    print("Content:")
    print(documents[i])
    print("-" * 60)