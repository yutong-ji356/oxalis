import numpy as np
from pathlib import Path

MEMORY_DIR = Path(__file__).resolve().parent.parent / "memory"
MEMORY_DIR.mkdir(exist_ok=True)


def save_embedding(name, embedding, trusted=False):

    category = "trusted" if trusted else "provisional"

    location_dir = MEMORY_DIR / name / category
    location_dir.mkdir(parents=True, exist_ok=True)

    index = 0

    while (location_dir / f"{index}.npy").exists():
        index += 1

    path = location_dir / f"{index}.npy"

    np.save(path, embedding)

    return path


def load_all_embeddings(trusted_only=False):

    memories = {}

    for location_dir in MEMORY_DIR.iterdir():

        if not location_dir.is_dir():
            continue

        embeddings = []

        categories = ["trusted"]

        if not trusted_only:
            categories.append("provisional")

        for category in categories:

            folder = location_dir / category

            for path in sorted(folder.glob("*.npy")):
                embeddings.append(np.load(path))

        if embeddings:
            memories[location_dir.name] = embeddings

    return memories


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as folder:

        MEMORY_DIR = Path(folder)

        rng = np.random.default_rng(42)

        a = rng.random(1280).astype(np.float32)
        b = rng.random(1280).astype(np.float32)

        save_embedding("bedroom", a, trusted=True)
        save_embedding("bedroom", b, trusted=False)

        all_memories = load_all_embeddings()

        trusted_memories = load_all_embeddings(
            trusted_only=True
        )

        print("Total embeddings:",
              len(all_memories["bedroom"]))

        print("Trusted embeddings:",
              len(trusted_memories["bedroom"]))