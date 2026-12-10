from embedding import get_embedding

result = get_embedding(
    "What is Artificial Intelligence?"
)

print("Embedding generated successfully!")
print("Vector dimensions:", len(result))
print("First five values:", result[:5])