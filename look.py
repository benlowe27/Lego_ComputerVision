import sys
import cv2
from pathlib import Path

# loads a a folder of images or a single image and displays each image, the shape of the image, and the color of the center pixel. 
# This is useful for checking that your images are being read correctly and that they are in the right format for your model.

def load_image(path):
    """Open an image, or raise an error if it can't be read."""
    img = cv2.imread(path)
    if img is None:
        raise ValueError(f"Couldn't open {path}")
    return img


def show_image(path, size=224):
    """Print basic info about an image and show it at model size."""
    img = load_image(path)
    h, w = img.shape[:2]
    print("Shape (height, width, channels):", img.shape)
    print("Center pixel (blue, green, red):", img[h // 2, w // 2])

    cv2.imshow("What the model will see", cv2.resize(img, (size, size)))
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python look.py <image or folder>")

    path = Path(sys.argv[1])
    if path.is_dir():
        for file in sorted(path.glob("*.jpg")):
            print(file.name)
            show_image(str(file))
    else:
        show_image(str(path))