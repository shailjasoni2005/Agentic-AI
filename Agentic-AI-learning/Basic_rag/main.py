from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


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

embeddings = model.encode(chunks)
print(embeddings)