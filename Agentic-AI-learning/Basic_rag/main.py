from sentence_transformers import SentenceTransformer # type: ignore
import chromadb # type: ignore
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("API_KEY")

gemini_client = genai.Client(api_key=api_key)

def load_document(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return text

document = load_document("documents/python_notes.txt")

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


model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(chunks)

chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = chroma_client.get_or_create_collection(
    name="python_notes"
)

collection.upsert(
    ids=[f"chunk_{i}" for i in range(len(chunks))],
    documents=chunks,
    embeddings=embeddings.tolist()
)


query = "What are the different data types in Python?"
query_embedding = model.encode([query]).tolist()

results = collection.query(
    query_embeddings=query_embedding,
    n_results=3 
)
retrieved_chunks = results["documents"][0]

context = "\n\n".join(retrieved_chunks)

question = "What are the different data types in Python?"


gemini_response = gemini_client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"""
    You are a helpful assistant.

    Answer the user's question using only the provided context.
    If the answer is not available in the context, say so.

    Context:
    {context}

    Question:
    {question}
    """
)

answer = gemini_response.text

print("\nFinal Answer:")
print(answer)
