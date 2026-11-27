import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

base_url = os.getenv("url")
api_key = os.getenv("API_KEY")

client = OpenAI(
    api_key=api_key,
    base_url=base_url
)

sentences = [ 
    "I want to learn python prpgramming.",
    "I want to study coding in python.",
    "I love making chocolate cakes."
]

for sentence in sentences:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input="Hello World"
    )

    embedding = response.data[0].embedding
    print("\nSentence: ", sentence)
    print("\nFirst 5 values : ", embedding[:5])
    print("Dimension: ", len(embedding))