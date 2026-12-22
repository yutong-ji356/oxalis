import numpy as np
from matcher import cosine_similarity


class LocationDiscovery:

    def __init__(self, threshold=0.75,
                 required_observations=5,
                 max_candidates=20):

        self.threshold = threshold
        self.required_observations = required_observations
        self.max_candidates = max_candidates

        self.clusters = {}
        self.next_id = 1

    def observe(self, embedding):

        best_id = None
        best_score = -1.0

        for cluster_id, cluster in self.clusters.items():

            score = cosine_similarity(
                embedding,
                cluster["centroid"]
            )

            if score > best_score:
                best_score = score
                best_id = cluster_id

        if best_id is None or best_score < self.threshold:

            if len(self.clusters) >= self.max_candidates:
                return None, 0, False

            best_id = f"candidate_{self.next_id:03d}"
            self.next_id += 1

            self.clusters[best_id] = {
                "centroid": embedding.copy(),
                "count": 1
            }

        else:

            cluster = self.clusters[best_id]

            cluster["count"] += 1

            cluster["centroid"] += (
                embedding - cluster["centroid"]
            ) / cluster["count"]

        count = self.clusters[best_id]["count"]

        ready = count >= self.required_observations

        return best_id, count, ready

if __name__ == "__main__":

    discovery = LocationDiscovery()

    rng = np.random.default_rng(42)

    a = np.zeros(1280, dtype=np.float32)
    a[0] = 1

    b = np.zeros(1280, dtype=np.float32)
    b[1] = 1

    for i in range(6):

        observation = a + rng.normal(
            0, 0.005, a.shape
        ).astype(np.float32)

        print(discovery.observe(observation))

    print("\nDifferent environment:")

    for i in range(3):

        observation = b + rng.normal(
            0, 0.005, b.shape
        ).astype(np.float32)

        print(discovery.observe(observation))