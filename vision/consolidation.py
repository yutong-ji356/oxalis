import numpy as np
import shutil

from memory import MEMORY_DIR
from matcher import cosine_similarity

ARCHIVE_DIR = MEMORY_DIR.parent / "archive"


def consolidate_location(name, dry_run=True):

    location_dir = MEMORY_DIR / name

    trusted_paths = sorted(
        (location_dir / "trusted").glob("*.npy")
    )

    provisional_paths = sorted(
        (location_dir / "provisional").glob("*.npy")
    )

    retained = [
        np.load(path) for path in trusted_paths
    ]

    candidates = []

    for path in provisional_paths:

        embedding = np.load(path)

        redundant = any(
            cosine_similarity(embedding, reference) >= 0.97
            for reference in retained
        )

        if redundant:
            candidates.append(path)
        else:
            retained.append(embedding)

    print("Location:", name)
    print("Trusted count:", len(trusted_paths))
    print("Provisional count:", len(provisional_paths))
    print("Archive candidates:", len(candidates))

    for source in candidates:

        print("Candidate:", source.name)

        if not dry_run:

            destination = ARCHIVE_DIR / name / "provisional"
            destination.mkdir(parents=True, exist_ok=True)

            target = destination / source.name

            if target.exists():
                print("Archive conflict. Skipping.")
                continue

            shutil.move(str(source), str(target))

    return candidates


if __name__ == "__main__":
    consolidate_location("bedroom", dry_run=True)