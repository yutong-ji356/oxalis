import numpy as np

def cosine_similarity(a, b):
    dot_product = np.dot(a, b)

    magnitude_a = np.linalg.norm(a)
    magnitude_b = np.linalg.norm(b)

    denominator = magnitude_a * magnitude_b

    if denominator == 0:
        return 0.0

    similarity = dot_product / denominator
    return float(similarity)

def find_best_match(query, memories):
    best_name = None
    best_score = -1.0

    for name, embeddings in memories.items():

        for embedding in embeddings:
            score = cosine_similarity(query, embedding)

            if best_name is None or score > best_score:
                best_score = score
                best_name = name

    return best_name, best_score

def rank_locations(query, memories):
    rankings = []

    for name, embeddings in memories.items():

        if not embeddings:
            continue

        best_score = max(
            cosine_similarity(query, embedding)
            for embedding in embeddings
        )

        rankings.append((name, best_score))

    rankings.sort(
        key=lambda item: item[1],
        reverse=True
    )

    return rankings
# Test
if __name__ == "__main__":
    a = np.array([1, 2, 3])
    b = np.array([2, 4, 6])
    c = np.array([3, 2, 1])

    print("A vs A:", cosine_similarity(a, a))
    print("A vs B:", cosine_similarity(a, b))
    print("A vs C:", cosine_similarity(a, c))