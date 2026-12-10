from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

from embedding import get_embedding
from similarity import cosine_similarity


BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_PATH = Path(
    os.getenv("KNOWLEDGE_PATH", "knowledge")
)

if not KNOWLEDGE_PATH.is_absolute():
    KNOWLEDGE_PATH = BASE_DIR / KNOWLEDGE_PATH


def load_documents():

    documents = []

    if not KNOWLEDGE_PATH.exists():
        raise FileNotFoundError(
            f"Knowledge folder not found: {KNOWLEDGE_PATH}"
        )

    for file_path in sorted(KNOWLEDGE_PATH.glob("*.txt")):

        content = file_path.read_text(encoding="utf-8")

        for paragraph in content.split("\n\n"):

            paragraph = paragraph.strip()

            if paragraph:
                documents.append({
                    "filename": file_path.name,
                    "content": paragraph
                })

    if not documents:
        raise ValueError("No knowledge content found")

    return documents


def create_document_embeddings(documents):

    indexed_documents = []

    for document in documents:

        embedding = get_embedding(document["content"])

        indexed_documents.append({
            "filename": document["filename"],
            "content": document["content"],
            "embedding": embedding
        })

    return indexed_documents


def retrieve(query, indexed_documents, top_k=4):

    query_embedding = get_embedding(query)

    scores = []

    for document in indexed_documents:

        score = cosine_similarity(
            query_embedding,
            document["embedding"]
        )

        scores.append({
            "filename": document["filename"],
            "content": document["content"],
            "score": score
        })

    scores.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return scores[:top_k]