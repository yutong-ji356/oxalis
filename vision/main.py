import time

from camera import capture, close_camera
from preprocess import preprocess
from encoder import encode
from manager import retain_observation
from tracker import LocationTracker
from scheduler import CaptureScheduler
from working_memory import WorkingMemory
from discovery_manager import DiscoveryManager


def capture_embedding():

    frame = capture()
    processed = preprocess(frame)

    return encode(processed)


def main():

    tracker = LocationTracker(required_matches=3)
    scheduler = CaptureScheduler()
    working_memory = WorkingMemory(capacity=10)
    discovery = DiscoveryManager()

    print("Oxalis started in autonomous mode.")

    try:

        while True:

            embedding = capture_embedding()

            name, score, margin, status, confirmed = (
                retain_observation(
                    embedding,
                    tracker,
                    working_memory
                )
            )

            print("\n--- Observation ---")
            print("Known location:", name)
            print("Similarity:", score)
            print("Status:", status)
            print("Confirmed:", confirmed)

            if status == "unknown":

                location_id, discovery_status = (
                    discovery.process(embedding)
                )

                print("Discovery ID:", location_id)
                print("Discovery status:", discovery_status)

            print("Discovered locations:",
                  len(discovery.memories))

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