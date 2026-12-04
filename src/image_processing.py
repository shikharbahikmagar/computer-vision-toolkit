import cv2
import numpy as np


def load_image(path: str) -> np.ndarray:
    """Load an image in grayscale format."""

    image = cv2.imread(path, cv2.IMREAD_GRAYSCALE)

    if image is None:
        raise FileNotFoundError(f"Could not load image: {path}")

    return image
