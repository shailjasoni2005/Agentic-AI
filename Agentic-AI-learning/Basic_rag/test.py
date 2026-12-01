import requests

r = requests.get(
    "https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/resolve/main/config.json"
)

print(r.status_code)
print(r.url)
print(r.text[:500])