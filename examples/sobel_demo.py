import cv2
import matplotlib.pyplot as plt

from src.image_processing import load_image
from src.edge_detection import sobel_edge_detection

image = load_image("data/sample.jpeg")

edges = sobel_edge_detection(image)

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(image, cmap="gray")
plt.title("Original Image")

plt.subplot(1, 2, 2)
plt.imshow(edges, cmap="gray")
plt.title("Sobel Edge Detection")

plt.show()
