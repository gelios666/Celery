import cv2
import numpy as np


MODEL_PATH = "EDSR_x2.pb"


sr = cv2.dnn_superres.DnnSuperResImpl_create()

sr.readModel(MODEL_PATH)

sr.setModel("edsr", 2)


def upscale_image_bytes(image_bytes: bytes) -> bytes:
    image_array = np.frombuffer(
        image_bytes,
        np.uint8
    )

    image = cv2.imdecode(
        image_array,
        cv2.IMREAD_COLOR
    )

    if image is None:
        raise ValueError("Invalid image file")

    upscaled = sr.upsample(image)

    success, encoded_image = cv2.imencode(
        ".jpg",
        upscaled
    )

    if not success:
        raise RuntimeError(
            "Failed to encode image"
        )

    return encoded_image.tobytes()