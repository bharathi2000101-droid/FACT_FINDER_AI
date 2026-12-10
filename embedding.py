import os
import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434"
).rstrip("/")

EMBED_MODEL = os.getenv(
    "EMBED_MODEL",
    "nomic-embed-text:latest"
)


def get_embedding(text):

    if not text.strip():
        raise ValueError("Text cannot be empty")

    response = requests.post(
        f"{OLLAMA_URL}/api/embed",
        json={
            "model": EMBED_MODEL,
            "input": text
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["embeddings"][0]