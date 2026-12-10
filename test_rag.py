
from rag_pipeline import (
    initialize_knowledge,
    answer_question
)

print("Initializing AI FactFinder...")

indexed_documents = initialize_knowledge()

question = "What is Artificial Intelligence?"

print("\nQuestion:", question)

result = answer_question(
    question,
    indexed_documents
)

print("\n========== AI ANSWER ==========")
print(result["answer"])

print("\n========== SOURCES ==========")

for source in result["sources"]:
    print("\nFile:", source["filename"])
    print("Similarity:", source["similarity"])
    print("Content:", source["content"])
