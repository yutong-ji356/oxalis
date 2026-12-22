from discovery import LocationDiscovery
from discovered_memory import save_discovered, load_discovered
from matcher import find_best_match


class DiscoveryManager:

    def __init__(self):

        self.discovery = LocationDiscovery()
        self.memories = load_discovered()
        self.threshold = 0.85

    def process(self, embedding):

        name, score = find_best_match(
            embedding, self.memories
        )
        print("Best discovered match:", name)
        print("Discovered similarity:", round(score, 4))

        if name is not None and score >= self.threshold:
            return name, "existing"

        candidate_id, count, ready = (
            self.discovery.observe(embedding)
        )

        print("Candidate observations:", count)
        print("Active clusters:", len(self.discovery.clusters))

        if candidate_id is None:
            return None, "buffer_full"

        if not ready:
            return candidate_id, "learning"

        centroid = self.discovery.clusters[
            candidate_id
        ]["centroid"].copy()

        name, score = find_best_match(
            centroid, self.memories
        )

        if name is not None and score >= self.threshold:

            del self.discovery.clusters[candidate_id]

            return name, "existing"

        name = save_discovered(centroid)

        self.memories[name] = [centroid]

        del self.discovery.clusters[candidate_id]

        return name, "discovered"

if __name__ == "__main__":

    import numpy as np
    import tempfile
    from pathlib import Path
    import discovered_memory

    with tempfile.TemporaryDirectory() as folder:

        discovered_memory.DISCOVERY_DIR = Path(folder)

        manager = DiscoveryManager()

        a = np.zeros(1280, dtype=np.float32)
        a[0] = 1

        b = np.zeros(1280, dtype=np.float32)
        b[1] = 1

        print("First environment:")

        for i in range(7):
            print(manager.process(a))

        print("\nSecond environment:")

        for i in range(7):
            print(manager.process(b))

        print("\nSimulating restart:")

        manager = DiscoveryManager()

        print(manager.process(a))
        print(manager.process(b))

        assert len(manager.memories) == 2

        print("PASS")