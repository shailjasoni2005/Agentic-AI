import chromadb

client = chromadb.Client()

collection = client.create_collection(
    name = "company_documents"
)

collection.add(
    ids = ["doc1","doc2","doc3"],
    documents = [
        "Python is a programming language",
        "Machine learning is a branch of artificial intelligence.",
        "ChromaDB is a vector database."
    ],
    metadatas=[
        {"topic": "python"},
        {"topic": "Machine learning"},
        {"topic": "vector database"}
    ]
)

# results = collection.get(include=["documents", "metadatas", "embeddings"])

results = collection.query(
    query_texts=["Tell me about AI"],
    n_results=2,
    # include=["documents","distances"]
    where={"topic" : "Machine learning"}
)
print(results)