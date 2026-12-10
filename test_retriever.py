
from retriever import (
    load_documents,
    create_document_embeddings,
    retrieve
)

print("Loading knowledge documents...")

documents = load_documents()

print("Total paragraphs:", len(documents))

print("Creating embeddings...")

indexed_documents = create_document_embeddings(documents)

print("Embeddings created successfully!")

question = "What is Artificial Intelligence?"

results = retrieve(
    question,
    indexed_documents,
    top_k=4
)

print("\n===== RETRIEVED RESULTS =====")

for item in results:

    print("\nFile:", item["filename"])
    print("Similarity:", round(item["score"], 4))
    print("Content:", item["content"])
