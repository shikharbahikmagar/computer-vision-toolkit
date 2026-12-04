import numpy as np


def sobel_edge_detection(image: np.ndarray) -> np.ndarray:
    """
    Detect edges using the Sobel operator.

    Args:
        image: Grayscale image as a NumPy array.

    Returns:
        Edge magnitude image normalized to uint8.
    """

    image = image.astype(np.float32)

    gx_kernel = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ])

    gy_kernel = np.array([
        [-1, -2, -1],
        [ 0,  0,  0],
        [ 1,  2,  1]
    ])

    height, width = image.shape

    gx = np.zeros((height, width), dtype=np.float32)
    gy = np.zeros((height, width), dtype=np.float32)

    for y in range(1, height - 1):
        for x in range(1, width - 1):
            region = image[y-1:y+2, x-1:x+2]

            gx[y, x] = np.sum(region * gx_kernel)
            gy[y, x] = np.sum(region * gy_kernel)

    magnitude = np.sqrt(gx**2 + gy**2)

    max_value = magnitude.max()

    if max_value > 0:
        magnitude = (magnitude / max_value) * 255

    return magnitude.astype(np.uint8)
