import cv2
import numpy as np

def preprocess(frame):

    # Resize image to 224 x 224
    resized = cv2.resize(
        frame,
        (224, 224),
        interpolation=cv2.INTER_AREA
    )

    # Convert BGR to RGB
    rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)

    # Convert uint8 to float32 and normalize
    normalized = rgb.astype(np.float32) / 127.5 - 1.0

    return normalized