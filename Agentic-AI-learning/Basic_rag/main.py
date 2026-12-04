from sentence_transformers import SentenceTransformer # type: ignore
import chromadb # type: ignore
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("url")
)

def load_document(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return text

document = load_document("documents/python_notes.txt")
# print(document)

def split_into_chunks(text,chunk_size=150, overlap=30):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

chunks = split_into_chunks(document)

# for i, chunk in enumerate(chunks):
#     print(f"\nChunk {i+1}:")
#     print(chunk)

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(chunks)
# print(embeddings)

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="python_notes"
)

collection.upsert(
    ids=[f"chunk_{i}" for i in range(len(chunks))],
    documents=chunks,
    embeddings=embeddings.tolist()
)

# print("Total records:", collection.count())
# print(collection.peek())
# print("Total document length:", len(document))
# print("Total chunks:", len(chunks))
# print("Total embeddings:", len(embeddings))
# print("Embedding shape:", embeddings.shape)

query = "What are the different data types in Python?"
query_embedding = model.encode([query]).tolist()

results = collection.query(
    query_embeddings=query_embedding,
    n_results=3 
)
# print(results["documents"])
retrieved_chunks = results["documents"][0]

context = "\n\n".join(retrieved_chunks)
# for chunk in retrieved_chunks:
#     print(chunk)
#     print("--------------------------------------------------")

question = "What are the different data types in Python?"

response = client.chat.completions.create(
    model="grok-4",
    messages=[
        {
            "role": "system",
            "content": "Answer the user's question using only the provided context. If the answer is not available in the context, say so."
        },
        {
            "role": "user",
            "content": f"""
            Context:
            {context}

            Question:
            {question}
            """
        }
    ]
)

answer = response.choices[0].message.content

print("\nFinal Answer:")
print(answer)
