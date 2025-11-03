import os
from PIL import Image
import numpy as np
import cv2  # OpenCV

def extract_color_histogram(image_path, bins=(8, 8, 8)):
    """Extract a 3D color histogram from the image."""
    image = cv2.imread(image_path)
    if image is None:
        print(f"Error: Could not read {image_path}")
        return None
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    hist = cv2.calcHist([image], [0, 1, 2], None, bins,
                        [0, 256, 0, 256, 0, 256])
    cv2.normalize(hist, hist)
    return hist.flatten()

# Example usage
if _name_ == "_main_":
    folder = "images"  # Put some sample images here
    features = {}
    for filename in os.listdir(folder):
        if filename.lower().endswith((".jpg", ".png", ".jpeg")):
            path = os.path.join(folder, filename)
            features[filename] = extract_color_histogram(path)
    print("Feature extraction done. Extracted features for", len(features), "images.")