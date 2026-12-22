import time

from camera import capture, close_camera
from preprocess import preprocess
from encoder import encode
from manager import retain_observation
from tracker import LocationTracker
from scheduler import CaptureScheduler
from labeling import identify_location
from working_memory import WorkingMemory


def capture_embedding():
    frame = capture()
    processed = preprocess(frame)
    return encode(processed)


def main():

    tracker = LocationTracker(required_matches=3)
    scheduler = CaptureScheduler()
    working_memory = WorkingMemory(capacity=10)

    print("Oxalis started.")

    try:
        while True:

            embedding = capture_embedding()

            name, score, margin, status, confirmed = (
                retain_observation(
                    embedding, tracker, working_memory
                )
            )

            print("\nCandidate:", name)
            print("Similarity:", score)
            print("Margin:", margin)
            print("Status:", status)
            print("Confirmed:", confirmed)
            print("Buffer size:", working_memory.size())

            if status in ("unknown", "ambiguous"):
                identify_location(embedding)

            interval = scheduler.update(
                status, confirmed
            )

            print("Next capture:", interval, "seconds")

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nOxalis stopped.")

    finally:
        close_camera()


if __name__ == "__main__":
    main()