"""
Image Preprocessing Module for AI-Powered Crop Disease Advisor.
Handles validation, color conversion, resizing, and preparation of leaf images.
"""

from typing import Tuple, Union, BinaryIO
import numpy as np
from PIL import Image, UnidentifiedImageError

# Standard target dimensions expected by MobileNetV2
TARGET_SIZE: Tuple[int, int] = (224, 224)


def validate_image(image_file: Union[str, bytes, BinaryIO, Image.Image]) -> Tuple[bool, str]:
    """
    Validates whether the provided file, buffer, or PIL object is an openable, non-corrupt image.

    Args:
        image_file: File path, file-like buffer, byte stream, or PIL Image object.

    Returns:
        Tuple[bool, str]: (is_valid, message_or_error)
    """
    if isinstance(image_file, Image.Image):
        return True, "Valid image"
    try:
        with Image.open(image_file) as img:
            img.verify()
        return True, "Valid image"
    except (UnidentifiedImageError, OSError, ValueError) as err:
        return False, f"Invalid or corrupted image format: {str(err)}"
    except Exception as err:
        return False, f"Unexpected error reading image: {str(err)}"


def load_and_preprocess_image(
    image_file: Union[str, bytes, BinaryIO, Image.Image],
    target_size: Tuple[int, int] = TARGET_SIZE
) -> Tuple[np.ndarray, Image.Image]:
    """
    Loads an image, converts to 3-channel RGB, resizes to target_size (224x224),
    and converts to float32 NumPy array ready for the model.

    Note on Normalization:
    The saved end-to-end MobileNetV2 model contains an internal mobilenet_v2.preprocess_input
    layer (TrueDivide by 127.5 and Subtract 1.0). Therefore, this function outputs
    pixel values in [0, 255] as float32 with shape (1, 224, 224, 3), perfectly matching
    the training pipeline without double normalization.

    Args:
        image_file: File path, uploaded file buffer, or existing PIL Image.
        target_size: (width, height) tuple, defaults to (224, 224).

    Returns:
        Tuple[np.ndarray, Image.Image]:
            - np.ndarray: Batch tensor of shape (1, 224, 224, 3) with float32 values [0, 255].
            - Image.Image: Clean RGB PIL Image object for display in UI.
    """
    # Open image or use directly if already a PIL Image
    if isinstance(image_file, Image.Image):
        pil_img = image_file.convert("RGB")
    else:
        pil_img = Image.open(image_file).convert("RGB")

    # High-quality bicubic/lanczos resampling for optimal feature preservation
    resized_img = pil_img.resize(target_size, Image.Resampling.LANCZOS)

    # Convert PIL Image to float32 NumPy array
    img_array = np.array(resized_img, dtype=np.float32)

    # Expand dims to create batch dimension: (224, 224, 3) -> (1, 224, 224, 3)
    batch_tensor = np.expand_dims(img_array, axis=0)

    return batch_tensor, pil_img
