import numpy as np
import time

from matcher import find_best_match
from forgetting import find_redundant


def generate_dataset():
    rng = np.random.default_rng(42)

    embeddings = []

    for i in range(100):
        original = rng.random(1280).astype(np.float32)

        embeddings.append(original)

        for j in range(9):
            variation = original + rng.normal(
                0, 0.03, original.shape
            ).astype(np.float32)

            embeddings.append(variation)

    return embeddings


def benchmark_search(query, embeddings, trials=20):
    memories = {"test_location": embeddings}

    start = time.perf_counter()

    for i in range(trials):
        find_best_match(query, memories)

    elapsed = time.perf_counter() - start

    return elapsed / trials


if __name__ == "__main__":
    embeddings = generate_dataset()

    query = embeddings[0].copy()

    before_count = len(embeddings)

    before_bytes = sum(
        e.nbytes for e in embeddings
    )

    before_time = benchmark_search(
        query, embeddings
    )

    start = time.perf_counter()

    retained, redundant = find_redundant(embeddings)

    consolidation_time = time.perf_counter() - start

    reduced = [embeddings[i] for i in retained]

    after_count = len(reduced)

    after_bytes = sum(
        e.nbytes for e in reduced
    )

    after_time = benchmark_search(query, reduced)

    print("\n--- BEFORE FORGETTING ---")
    print("Embeddings:", before_count)
    print("Memory (MB):", before_bytes / 1e6)
    print("Search (ms):", before_time * 1000)

    print("\n--- AFTER FORGETTING ---")
    print("Embeddings:", after_count)
    print("Memory (MB):", after_bytes / 1e6)
    print("Search (ms):", after_time * 1000)

    print("\n--- PERFORMANCE ---")
    print("Storage reduction (%):",
          100 * (1 - after_bytes / before_bytes))

    print("Search speedup:",
          before_time / after_time)

    print("Consolidation time (s):",
          consolidation_time)