import cv2
import time

camera = None


def capture():
    global camera

    if camera is None:
        camera = cv2.VideoCapture(0)

        if not camera.isOpened():
            raise RuntimeError("Camera could not open")

        time.sleep(2)

    success, frame = camera.read()

    if not success:
        raise RuntimeError("Capture failed")

    return frame


def close_camera():
    global camera

    if camera is not None:
        camera.release()
        camera = None