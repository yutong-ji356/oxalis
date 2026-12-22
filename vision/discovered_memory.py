import numpy as np
from pathlib import Path

DISCOVERY_DIR = (
    Path(__file__).resolve().parent.parent
    / "discovered_memory"
)

DISCOVERY_DIR.mkdir(exist_ok=True)


def save_discovered(embedding):

    index = 1

    while True:
        name = f"location_{index:04d}"
        path = DISCOVERY_DIR / f"{name}.npy"

        if not path.exists():
            break

        index += 1

    np.save(path, embedding)

    return name


def load_discovered():

    memories = {}

    for path in sorted(DISCOVERY_DIR.glob("*.npy")):
        memories[path.stem] = [np.load(path)]

    return memories


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as folder:

        DISCOVERY_DIR = Path(folder)

        a = np.zeros(1280, dtype=np.float32)
        a[0] = 1

        b = np.zeros(1280, dtype=np.float32)
        b[1] = 1

        print("Saved:", save_discovered(a))
        print("Saved:", save_discovered(b))

        memories = load_discovered()

        print("Stored locations:")

        for name in memories:
            print(name)

        assert len(memories) == 2

        print("PASS")