import numpy as np
from tensorflow.keras.applications import MobileNetV2

model = MobileNetV2(
    weights="imagenet",
    include_top=False,
    pooling="avg",
    input_shape=(224, 224, 3)
)

def encode(image):
    batch = np.expand_dims(image, axis=0)

    embedding = model(batch, training=False)

    return embedding.numpy()[0]