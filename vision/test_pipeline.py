import numpy as np
import tempfile
from pathlib import Path

import memory
import consolidation

from manager import retain_observation
from tracker import LocationTracker
from scheduler import CaptureScheduler
from working_memory import WorkingMemory


def run_tests():

    rng = np.random.default_rng(42)

    bedroom = np.zeros(1280, dtype=np.float32)
    bedroom[0] = 1

    kitchen = np.zeros(1280, dtype=np.float32)
    kitchen[1] = 1

    variation = 0.92 * bedroom
    variation[2] = np.sqrt(1 - 0.92**2)

    ambiguous = bedroom + kitchen

    unknown = np.zeros(1280, dtype=np.float32)
    unknown[3] = 1

    with tempfile.TemporaryDirectory() as folder:

        memory.MEMORY_DIR = Path(folder)
        consolidation.MEMORY_DIR = Path(folder)

        memory.save_embedding(
            "bedroom", bedroom, trusted=True
        )

        memory.save_embedding(
            "kitchen", kitchen, trusted=True
        )

        tracker = LocationTracker(required_matches=3)
        scheduler = CaptureScheduler()
        buffer = WorkingMemory(capacity=10)

        def observe(embedding):
            result = retain_observation(
                embedding, tracker, buffer
            )

            name, score, margin, status, confirmed = result

            interval = scheduler.update(
                status, confirmed
            )

            print("Location:", name)
            print("Status:", status)
            print("Confirmed:", confirmed)
            print("Interval:", interval)

            return result, interval

        def count(name):
            memories = memory.load_all_embeddings()
            return len(memories[name])

        print("\nTEST 1: Duplicate")

        result, _ = observe(bedroom)

        assert result[3] == "duplicate"
        assert count("bedroom") == 1

        print("PASS")

        print("\nTEST 2: Temporal confirmation")

        tracker = LocationTracker(required_matches=3)

        for i in range(2):
            result, _ = observe(variation)

            assert result[3] == "recognized"
            assert result[4] is False
            assert count("bedroom") == 1

        result, _ = observe(variation)

        assert result[4] is True
        assert count("bedroom") == 2

        print("PASS")

        print("\nTEST 3: Unknown location")

        result, interval = observe(unknown)

        assert result[3] == "unknown"
        assert interval == 5
        assert count("bedroom") == 2

        print("PASS")

        print("\nTEST 4: Adaptive scheduling")

        for i in range(5):
            result, interval = observe(bedroom)

        assert interval == 60
        assert count("bedroom") == 2

        print("PASS")

        print("\nTEST 5: Ambiguous recognition")

        shared = np.zeros(1280, dtype=np.float32)
        shared[4] = 1

        memory.save_embedding(
            "bedroom", shared, trusted=True
        )

        memory.save_embedding(
            "kitchen", shared, trusted=True
        )

        before = count("bedroom")

        result, interval = observe(shared)

        assert result[3] == "ambiguous"
        assert result[4] is False
        assert interval == 5
        assert count("bedroom") == before

        print("PASS")

        print("\nTEST 6: Trusted verification")

        memory.save_embedding(
            "bedroom", unknown, trusted=False
        )

        unsupported = 0.92 * unknown
        unsupported[5] = np.sqrt(1 - 0.92**2)

        before = count("bedroom")

        for i in range(3):
            result, _ = observe(unsupported)

        assert result[3] == "recognized"
        assert result[4] is True
        assert count("bedroom") == before

        print("PASS")

        print("\nTEST 7: Safe consolidation")

        duplicate_path = memory.save_embedding(
            "bedroom", bedroom, trusted=False
        )

        candidates = consolidation.consolidate_location(
            "bedroom", dry_run=True
        )

        assert duplicate_path in candidates

        assert all(
            path.parent.name == "provisional"
            for path in candidates
        )

        assert duplicate_path.exists()

        print("PASS")

        print("\nALL 7 TESTS PASSED")


if __name__ == "__main__":
    run_tests()