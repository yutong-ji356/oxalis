#only for acquiring images

import cv2
import time

def capture():
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        camera.release()
        raise RuntimeError("Camera could not open")

    start = time.time()
    success = False
    frame = None

    while time.time() - start < 2:
        success, frame = camera.read()

    camera.release()

    if not success:
        raise RuntimeError("Capture failed")

    return frame