from matcher import cosine_similarity

def find_redundant(embeddings, threshold=0.97):
    retained = []
    redundant = []

    for i, embedding in enumerate(embeddings):
        is_redundant = False

    for j in retained:
        score = cosine_similarity(embedding, embeddings[j])

        if score >= threshold:
            is_redundant = True
            break

    if is_redundant:
        redundant.append(i)
    else:
        retained.append(i)

    return retained, redundant

#TEST
if __name__ == "__main__":
    import numpy as np

    rng = np.random.default_rng(42)

    a = rng.random(1280).astype(np.float32)

    b = a.copy()

    c = a + rng.normal(
        0, 0.03, a.shape
    ).astype(np.float32)

    d = rng.random(1280).astype(np.float32)

    e = rng.random(1280).astype(np.float32)

    embeddings = [a, b, c, d, e]

    retained, redundant = find_redundant(embeddings)

    print("Original count:", len(embeddings))
    print("Retained indices:", retained)
    print("Redundant indices:", redundant)
    print("Retained count:", len(retained))