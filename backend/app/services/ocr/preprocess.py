import cv2
import numpy as np
from PIL import Image

def preprocess_image(img: Image.Image) -> np.ndarray:
    """
    Convert PIL image to OpenCV grayscale, apply thresholding and denoise.
    """
    # Convert PIL Image to OpenCV array
    img_cv = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

    # Apply adaptive thresholding
    thresh = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 11, 2
    )

    # Optional: denoise
    denoised = cv2.medianBlur(thresh, 3)

    return denoised
