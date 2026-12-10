from similarity import cosine_similarity

vec1 = [1, 0, 1]
vec2 = [1, 0, 1]

score = cosine_similarity(vec1, vec2)

print("Cosine Similarity:", score)