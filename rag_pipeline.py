

import os
import requests
from dotenv import load_dotenv

from retriever import (
    load_documents,
    create_document_embeddings,
    retrieve
)

load_dotenv()

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434"
).rstrip("/")

LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "llama3.2:latest"
)


# Initialize knowledge base
def initialize_knowledge():

    print("Loading AI FactFinder knowledge...")

    documents = load_documents()

    print("Total paragraphs:", len(documents))

    print("Creating embeddings...")

    indexed_documents = create_document_embeddings(
        documents
    )

    print("Knowledge base loaded successfully!")

    return indexed_documents


# Generate answer using Ollama
def answer_question(question, indexed_documents):

    if not question or not question.strip():
        return {
            "answer": "Please enter a question.",
            "sources": []
        }

    # Retrieve relevant documents
    results = retrieve(
        question,
        indexed_documents,
        top_k=4
    )

    if not results or results[0]["score"] < 0.30:

        return {
            "answer": "Information not found in knowledge base.",
            "sources": []
        }

    # Prepare context
    context = "\n\n".join(
        [
            f"Source: {item['filename']}\n"
            f"Content: {item['content']}"
            for item in results
        ]
    )

    # Create prompt
    prompt = f"""
You are AI FactFinder, a helpful knowledge assistant.

Instructions:
1. Answer using only the given context.
2. Give a complete and meaningful answer.
3. Explain in simple English.
4. Do not repeat only a heading.
5. Do not invent facts.
6. If the answer is not available, say:
Information not found in knowledge base.

Context:
{context}

Question:
{question}

Answer:
"""

    # Generate answer using Ollama
    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.1,
                "num_predict": 200
            }
        },
        timeout=180
    )

    response.raise_for_status()

    answer = response.json().get(
        "response",
        "Unable to generate answer."
    ).strip()

    # Return answer and sources
    return {
        "answer": answer,
        "sources": [
            {
                "filename": item["filename"],
                "content": item["content"],
                "similarity": round(item["score"], 4)
            }
            for item in results
        ]
    }
