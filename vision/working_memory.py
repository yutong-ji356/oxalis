from collections import deque #FIFO
import time


class WorkingMemory:

    def __init__(self, capacity=10):
        self.buffer = deque(maxlen=capacity)

    def add(self, embedding, name, score, status):
        observation = {
            "embedding": embedding.copy(),
            "name": name,
            "score": score,
            "status": status,
            "timestamp": time.time()
        }

        self.buffer.append(observation)

    def get_observations(self):
        return list(self.buffer)

    def clear(self):
        self.buffer.clear()

    def size(self):
        return len(self.buffer)


if __name__ == "__main__":
    import numpy as np

    memory = WorkingMemory(capacity=3)

    for i in range(5):
        embedding = np.full(1280, i, dtype=np.float32)

        memory.add(
            embedding,
            "bedroom",
            0.90,
            "ambiguous"
        )

        print("Added observation:", i)
        print("Buffer size:", memory.size())

    print("\nRemaining observations:")

    for observation in memory.get_observations():
        print(observation["embedding"][0])