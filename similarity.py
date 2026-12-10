import numpy as np


def cosine_similarity(vec1, vec2):

    a = np.array(vec1, dtype=float)
    b = np.array(vec2, dtype=float)

    if a.shape != b.shape:
        raise ValueError("Embedding dimensions do not match")

    denominator = (
        np.linalg.norm(a) *
        np.linalg.norm(b)
    )

    if denominator == 0:
        return 0.0

    return float(
        np.dot(a, b) / denominator
    )