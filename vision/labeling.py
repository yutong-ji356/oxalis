import re

from memory import load_all_embeddings, save_embedding


def identify_location(embedding):
    memories = load_all_embeddings()

    print("\nKnown locations:")

    for name in memories:
        print("-", name)

    name = input(
        "\nEnter location name or press Enter to skip: "
    ).strip().lower()

    if not name:
        print("Observation discarded.")
        return None

    if not re.fullmatch(r"[a-z0-9_-]+", name):
        print("Invalid location name.")
        return None

    if name in memories:
        print("Adding representation to:", name)

    else:
        print("Creating new location:", name)

    path = save_embedding(name, embedding, trusted=True)
    print("Saved to:", path)

    return name


if __name__ == "__main__":
    import numpy as np

    rng = np.random.default_rng(300)

    embedding = rng.random(1280).astype(np.float32)

    identify_location(embedding)