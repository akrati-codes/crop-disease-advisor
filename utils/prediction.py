"""
Prediction Engine Module for AI-Powered Crop Disease Advisor.
Loads the trained MobileNetV2 .keras model, runs inference on preprocessed tensors,
ranks top predictions, and enforces low-confidence safety guards.
"""

import os
import json
from typing import Dict, Any, List, Optional
import numpy as np
import tensorflow as tf

from .preprocessing import load_and_preprocess_image, validate_image
from .disease_info import get_disease_info
from .leaf_validator import (
    classify_image_category,
    check_botanical_presence,
    SUPPORTED_CROP_SIMILARITY_THRESHOLD
)

# For backward compatibility
check_botanical_color_signature = check_botanical_presence
LEAF_SIMILARITY_THRESHOLD = SUPPORTED_CROP_SIMILARITY_THRESHOLD

# Default project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_MODEL_PATH = os.path.join(BASE_DIR, "models", "crop_disease_model.keras")
DEFAULT_MAPPING_PATH = os.path.join(BASE_DIR, "models", "class_indices.json")

# Safety threshold: below 60% confidence, the model reports uncertainty
CONFIDENCE_THRESHOLD: float = 0.60


class CropDiseasePredictor:
    """
    Singleton-style predictor class that loads the trained Keras model and class mapping,
    providing high-performance inference and structured output.
    """

    def __init__(
        self,
        model_path: str = DEFAULT_MODEL_PATH,
        mapping_path: str = DEFAULT_MAPPING_PATH
    ):
        self.model_path = model_path
        self.mapping_path = mapping_path
        self.model: Optional[tf.keras.Model] = None
        self.class_indices: Dict[int, str] = {}
        self._load_mapping()
        self._load_model()

    def _load_mapping(self) -> None:
        """Loads the integer-to-class-name JSON mapping."""
        if not os.path.exists(self.mapping_path):
            raise FileNotFoundError(f"Class mapping file not found at: {self.mapping_path}")

        with open(self.mapping_path, "r", encoding="utf-8") as f:
            raw_map = json.load(f)
            # Ensure integer keys
            self.class_indices = {int(k): v for k, v in raw_map.items()}

    def _load_model(self) -> None:
        """Loads the trained Keras model with compile=False for pure inference."""
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Trained model not found at: {self.model_path}")

        # compile=False avoids optimizer mismatch warnings during inference
        self.model = tf.keras.models.load_model(self.model_path, compile=False)

    def predict(self, image_file: Any) -> Dict[str, Any]:
        """
        Executes complete prediction on an input image.

        Args:
            image_file: File path, file-like buffer, or uploaded Streamlit file.

        Returns:
            Dict containing:
                - success (bool)
                - is_confident (bool)
                - top_prediction (dict)
                - top3_predictions (list of dicts)
                - advisory (dict from disease_info)
                - error_message (str or None)
        """
        # Step 1: Validate input image
        is_valid, validation_msg = validate_image(image_file)
        if not is_valid:
            return {
                "success": False,
                "category": "CATEGORY_A",
                "is_confident": False,
                "is_leaf": False,
                "is_supported_crop": False,
                "error_message": validation_msg,
                "top_prediction": None,
                "top3_predictions": [],
                "advisory": None,
            }

        try:
            # Step 2: Preprocess into model-ready tensor
            # load_and_preprocess_image seeks to beginning if needed
            if hasattr(image_file, "seek"):
                image_file.seek(0)
            tensor, pil_img = load_and_preprocess_image(image_file)

            # Step 2b: Multi-stage Leaf & Crop Category Validation
            # Category A: Non-Plant Images (notebooks, phones, humans, animals, objects)
            # Category B: Genuine but Unsupported Plants (Champa, Rose, Neem, Tulsi, etc.)
            # Category C: Supported Crops (Bell Pepper, Potato, Tomato)
            base_model = self.model.get_layer("mobilenetv2_1.00_224")
            tensor_norm = (tensor / 127.5) - 1.0

            cat_result = classify_image_category(
                pil_img=pil_img,
                preprocessed_tensor=tensor_norm,
                base_feature_extractor=base_model
            )

            category = cat_result["category"]

            # If Category A or Category B, stop and return the specialized rejection
            if category in ("CATEGORY_A", "CATEGORY_B"):
                return {
                    "success": False,
                    "category": category,
                    "is_confident": False,
                    "is_leaf": cat_result["is_valid_plant"],
                    "is_supported_crop": cat_result["is_supported_crop"],
                    "leaf_similarity": cat_result.get("similarity", 0.0),
                    "color_stats": cat_result.get("color_stats", {}),
                    "error_message": cat_result["message"],
                    "top_prediction": None,
                    "top3_predictions": [],
                    "advisory": None,
                    "pil_image": pil_img
                }

            # Step 3: Reuse MobileNetV2 features for disease classification
            # Avoid running the MobileNetV2 backbone a second time.
            features = np.expand_dims(cat_result["features"], axis=0)

            raw_predictions = self.model.get_layer("Classification_Head")(
                features,
                training=False
            ).numpy()[0]

            # Step 4: Extract sorted indices (highest probability first)
            sorted_indices = np.argsort(raw_predictions)[::-1]
            top_idx = int(sorted_indices[0])
            top_confidence = float(raw_predictions[top_idx])
            top_class_name = self.class_indices.get(top_idx, "Unknown")

            # Extract top 3 predictions
            top3_list: List[Dict[str, Any]] = []
            for rank, idx in enumerate(sorted_indices[:3], start=1):
                cls_name = self.class_indices.get(int(idx), "Unknown")
                conf = float(raw_predictions[idx])
                clean_name = cls_name.replace("___", " - ").replace("__", " - ").replace("_", " ")
                top3_list.append({
                    "rank": rank,
                    "class_name": cls_name,
                    "display_name": clean_name,
                    "confidence": conf,
                    "confidence_percentage": round(conf * 100, 2),
                })

            # Step 5: Check confidence threshold
            is_confident = top_confidence >= CONFIDENCE_THRESHOLD

            # Step 6: Retrieve advisory information
            advisory = get_disease_info(top_class_name)

            return {
                "success": True,
                "category": "CATEGORY_C",
                "is_confident": is_confident,
                "is_leaf": True,
                "is_supported_crop": True,
                "leaf_similarity": cat_result.get("similarity", 1.0),
                "confidence_threshold": CONFIDENCE_THRESHOLD,
                "top_prediction": {
                    "class_name": top_class_name,
                    "display_name": top3_list[0]["display_name"],
                    "confidence": top_confidence,
                    "confidence_percentage": round(top_confidence * 100, 2),
                },
                "top3_predictions": top3_list,
                "advisory": advisory,
                "pil_image": pil_img,
                "error_message": None if is_confident else (
                    "Unable to confidently identify this disease (Confidence below 60%). "
                    "Please upload a clearer, well-lit photo of the affected leaf or consult an agricultural extension officer."
                ),
            }

        except Exception as err:
            return {
                "success": False,
                "is_confident": False,
                "error_message": f"An error occurred during prediction: {str(err)}",
                "top_prediction": None,
                "top3_predictions": [],
                "advisory": None,
            }


# Cached global predictor instance
_PREDICTOR_INSTANCE: Optional[CropDiseasePredictor] = None


def get_predictor() -> CropDiseasePredictor:
    """Factory function providing a reusable predictor instance."""
    global _PREDICTOR_INSTANCE
    if _PREDICTOR_INSTANCE is None:
        _PREDICTOR_INSTANCE = CropDiseasePredictor()
    return _PREDICTOR_INSTANCE
