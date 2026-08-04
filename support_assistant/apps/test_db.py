import chromadb

client = chromadb.PersistentClient(path="support_assistant/chroma_db")

collection = client.get_collection("Zepto_Docs")

print("Number of documents:", collection.count())