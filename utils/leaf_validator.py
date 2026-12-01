"""
Universal Multi-Stage Leaf & Image Validation Module for AgriAdvisor AI.

Distinguishes between three key image categories:
  - Category A: Non-Plant Images (notebooks, phones, humans, animals, buildings, vehicles, objects) -> Invalid Image
  - Category B: Genuine but Unsupported Plant Images (Champa, Rose, Neem, Tulsi, Mango, Ficus, etc.) -> Unsupported Plant
  - Category C: Genuine Supported Crop Images (Bell Pepper, Potato, Tomato) -> Continue to Disease Predictor

Multi-Stage Validation Architecture:
  Stage 1: Image file and format validation.
  Stage 2: Basic image quality, artifact, and flat non-biological surface checks.
  Stage 3: Multi-hue botanical foliar spectrum analysis (chlorophyll green, chlorotic yellow, necrotic brown, anthocyanin purple/red).
  Stage 4: Deep pretrained entity verification (detects domestic pets, electronic gadgets, apparel, vehicles, buildings).
  Stage 5: Dual-gate Solanaceae crop manifold & positive botanical evidence classification.
"""

import os
from typing import Tuple, Union, BinaryIO, Optional, Dict, Any
import numpy as np
from PIL import Image, UnidentifiedImageError
import cv2

# Path to the computed feature centroid
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CENTROID_PATH = os.path.join(BASE_DIR, "models", "leaf_feature_centroid.npy")

# Supported Crop Threshold: Supported Solanaceous crops (Pepper, Potato, Tomato)
# have cosine similarity >= 0.52 (mean ~0.78). Genuine unsupported plants typically score 0.33 to 0.48.
SUPPORTED_CROP_SIMILARITY_THRESHOLD: float = 0.52

# Minimum similarity for genuine botanical foliar manifold (under 0.31 indicates non-plant surfaces)
MIN_BOTANICAL_SIMILARITY_THRESHOLD: float = 0.31

# Pre-defined ImageNet class groups for non-plant entity verification
# 1. Electronics, Gadgets & Clocks
GADGET_CLASSES = {487, 508, 590, 605, 620, 673, 681, 782, 792, 759, 761, 526, 722, 530, 531, 892}
# 2. Domestic Pets & Mammals (Dogs 151-268, Cats 281-285)
DOMESTIC_PET_CLASSES = set(range(151, 286))
# 3. Human Apparel & Clothing (Excludes class 611 jigsaw_puzzle which matches foliar necrotic lesions)
PERSON_APPAREL_CLASSES = {614, 617, 834, 856, 841, 652, 474, 610, 869}
# 4. Vehicles & Transportation
VEHICLE_CLASSES = {407, 436, 444, 468, 475, 479, 511, 555, 609, 627, 654, 656, 665, 670, 671, 705, 717, 734, 751, 779, 817, 829, 864, 866, 867, 880, 895}
# 5. Buildings & Heavy Structures
STRUCTURE_CLASSES = {497, 498, 538, 598, 663, 698, 700, 729, 838}
# 6. Manufactured Household Objects, Sports Items, Containers & Paper Products (checked in Stage 5 for Cat B)
MANUFACTURED_OBJECT_CLASSES = {
    504, 968, 852, 898, 737, 440, 532, 526, 885, 904, 557, 549,
    478, 686, 446, 417, 722, 879, 724, 714, 677, 850
}

_IMAGENET_MODEL = None


def get_imagenet_validator() -> Any:
    """Returns a cached ImageNet-pretrained MobileNetV2 classifier."""
    global _IMAGENET_MODEL
    if _IMAGENET_MODEL is None:
        import tensorflow as tf
        _IMAGENET_MODEL = tf.keras.applications.MobileNetV2(weights="imagenet")
    return _IMAGENET_MODEL


def validate_file_format(image_file: Union[str, bytes, BinaryIO, Image.Image]) -> Tuple[bool, str]:
    """
    Stage 1: Validates whether the provided file or buffer is an openable, non-corrupt image.
    """
    if isinstance(image_file, Image.Image):
        return True, "Valid image object"
    try:
        with Image.open(image_file) as img:
            img.verify()
        return True, "Valid image format"
    except (UnidentifiedImageError, OSError, ValueError) as err:
        return False, f"Invalid or corrupted image format: {str(err)}"
    except Exception as err:
        return False, f"Unexpected error reading image: {str(err)}"


def analyze_foliar_texture(pil_img: Image.Image) -> Dict[str, float]:
    """
    Computes spatial frequency and texture descriptors:
      - Laplacian variance (focus / high-frequency texture)
      - Canny edge density (vascular venation & margin structure)
      - Gradient directional anisotropy (biological branching vs single-axis artificial reflection)
    """
    rgb_arr = np.array(pil_img.convert("RGB"))
    gray = cv2.cvtColor(rgb_arr, cv2.COLOR_RGB2GRAY)

    lap = cv2.Laplacian(gray, cv2.CV_64F)
    lap_var = float(np.var(lap))

    edges = cv2.Canny(gray, 50, 150)
    edge_ratio = float(np.mean(edges > 0))

    gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    mean_gx = float(np.mean(np.abs(gx)))
    mean_gy = float(np.mean(np.abs(gy)))
    dir_ratio = float(mean_gx / (mean_gy + 1e-5))

    return {
        "lap_var": round(lap_var, 1),
        "edge_ratio": round(edge_ratio, 4),
        "dir_ratio": round(dir_ratio, 2)
    }


def check_botanical_presence(pil_img: Image.Image) -> Tuple[bool, Dict[str, Any]]:
    """
    Stage 3: Multi-Hue Botanical Foliar Spectrum Analysis.
    Evaluates color space properties for botanical characteristics across:
      - Chlorophyll foliage (green, lime, emerald, deep olive)
      - Non-green foliar pigments (chlorotic yellow, necrotic brown, anthocyanin red/purple)
    Rejects completely artificial monochrome pages, text documents, or non-botanical color spreads.
    """
    rgb_arr = np.array(pil_img.convert("RGB"), dtype=np.float32)
    hsv_arr = cv2.cvtColor(rgb_arr.astype(np.uint8), cv2.COLOR_RGB2HSV)
    gray_arr = cv2.cvtColor(rgb_arr.astype(np.uint8), cv2.COLOR_RGB2GRAY)

    h_ch = hsv_arr[:, :, 0]
    s_ch = hsv_arr[:, :, 1]
    v_ch = hsv_arr[:, :, 2]

    mean_sat = float(np.mean(s_ch))
    mean_gray = float(np.mean(gray_arr))

    # 1. Excess Green Index (ExG): ExG = 2*G - R - B
    r = rgb_arr[:, :, 0]
    g = rgb_arr[:, :, 1]
    b = rgb_arr[:, :, 2]
    exg = 2 * g - r - b
    green_pigment_ratio = float(np.mean(exg > 5.0))
    green_dominance = float(np.mean((g > b + 5) & (g > r - 15)))

    # 2. Multi-Hue Foliage Masks:
    # 2a. Chlorophyll green/olive/lime: H 20 to 98, S >= 18, V >= 18
    green_mask = (h_ch >= 20) & (h_ch <= 98) & (s_ch >= 18) & (v_ch >= 18)
    # 2b. Carotenoid / chlorotic yellow / necrotic brown: H 8 to 24, S >= 24, V >= 18
    yellow_brown_mask = (h_ch >= 8) & (h_ch < 24) & (s_ch >= 24) & (v_ch >= 18)
    # 2c. Anthocyanin / red / purple foliage: (H < 10 or H >= 150), S >= 28, V >= 22
    red_purple_mask = ((h_ch < 10) | (h_ch >= 150)) & (s_ch >= 28) & (v_ch >= 22)

    foliar_mask = green_mask | yellow_brown_mask | red_purple_mask
    foliar_pixel_ratio = float(np.mean(foliar_mask))

    # 3. Document / Notebook Paper Detection:
    # High average brightness (>160), very low saturation (<22), and near-zero chlorophyll pigment (<0.008).
    # Preserves leaves photographed on white paper (which possess localized chlorophyll).
    is_document_like = (mean_gray > 160.0) and (mean_sat < 22.0) and (green_pigment_ratio < 0.008)

    # Botanical decision logic:
    is_plant_candidate = False
    if not is_document_like:
        # Green leaf path
        if (green_pigment_ratio >= 0.025) or (green_dominance >= 0.025):
            is_plant_candidate = True
        # Non-green leaf path (chlorotic yellow, necrotic brown, or anthocyanin red/purple)
        elif (foliar_pixel_ratio >= 0.04) and (mean_sat >= 22.0):
            is_plant_candidate = True

    stats = {
        "green_pigment_ratio": round(green_pigment_ratio, 4),
        "foliar_pixel_ratio": round(foliar_pixel_ratio, 4),
        "green_dominance": round(green_dominance, 4),
        "mean_sat": round(mean_sat, 1),
        "mean_gray": round(mean_gray, 1),
        "is_document_like": is_document_like
    }

    return is_plant_candidate, stats


def classify_image_category(
    pil_img: Image.Image,
    preprocessed_tensor: np.ndarray,
    base_feature_extractor: Any,
    centroid: Optional[np.ndarray] = None
) -> Dict[str, Any]:
    """
    Universal multi-stage image categorization:
      - 'CATEGORY_A': Non-Plant Image (notebooks, phones, humans, animals, vehicles, buildings, objects)
      - 'CATEGORY_B': Unsupported Plant Image (Champa, Rose, Neem, Tulsi, Mango, Ficus, etc.)
      - 'CATEGORY_C': Supported Crop Image (Bell Pepper, Potato, Tomato)
    """
    if centroid is None:
        if os.path.exists(CENTROID_PATH):
            centroid = np.load(CENTROID_PATH)
        else:
            centroid = None

    rgb_arr = np.array(pil_img.convert("RGB"))

    # -------------------------------------------------------------
    # STAGE 2: Basic Image Quality, Artifact & Texture Checks
    # -------------------------------------------------------------
    gray = cv2.cvtColor(rgb_arr, cv2.COLOR_RGB2GRAY)
    std_dev = float(np.std(gray))
    if std_dev < 5.0:
        return {
            "category": "CATEGORY_A",
            "is_valid_plant": False,
            "is_supported_crop": False,
            "similarity": 0.0,
            "color_stats": {},
            "message": "Invalid Image Detected! Image appears to be a uniform blank or solid color surface."
        }

    # Texture descriptor extraction
    texture_stats = analyze_foliar_texture(pil_img)
    lap_var = texture_stats["lap_var"]
    edge_ratio = texture_stats["edge_ratio"]
    dir_ratio = texture_stats["dir_ratio"]

    # Flat, featureless artificial surfaces (e.g. polished desks, plain sticky notes)
    if lap_var < 15.0 and edge_ratio < 0.005:
        return {
            "category": "CATEGORY_A",
            "is_valid_plant": False,
            "is_supported_crop": False,
            "similarity": 0.0,
            "color_stats": {},
            "message": "Invalid Image Detected! Surface lacks cellular or botanical foliar texture."
        }

    # -------------------------------------------------------------
    # STAGE 3: Multi-Hue Botanical Foliar Spectrum Analysis
    # -------------------------------------------------------------
    has_botanical_presence, color_stats = check_botanical_presence(pil_img)
    color_stats.update(texture_stats)

    if color_stats.get("is_document_like", False) or not has_botanical_presence:
        return {
            "category": "CATEGORY_A",
            "is_valid_plant": False,
            "is_supported_crop": False,
            "similarity": 0.0,
            "color_stats": color_stats,
            "message": "Invalid Image Detected! Please upload a clear image of a supported crop leaf."
        }

    # -------------------------------------------------------------
    # STAGE 4: Deep ImageNet Object & Entity Verification
    # -------------------------------------------------------------
    top1_idx = -1
    top1_prob = 0.0
    manuf_object_prob = 0.0

    try:
        import tensorflow as tf
        img_model = get_imagenet_validator()
        img_224 = pil_img.convert("RGB").resize((224, 224))
        x_img = np.expand_dims(tf.keras.applications.mobilenet_v2.preprocess_input(np.array(img_224, dtype=np.float32)), 0)
        in_preds = img_model(x_img, training=False).numpy()[0]

        top1_idx = int(np.argmax(in_preds))
        top1_prob = float(in_preds[top1_idx])

        gadget_prob = float(np.sum(in_preds[list(GADGET_CLASSES)]))
        vehicle_prob = float(np.sum(in_preds[list(VEHICLE_CLASSES)]))
        structure_prob = float(np.sum(in_preds[list(STRUCTURE_CLASSES)]))
        manuf_object_prob = float(np.sum(in_preds[list(MANUFACTURED_OBJECT_CLASSES)]))

        top_pet_prob = float(np.max(in_preds[list(DOMESTIC_PET_CLASSES)]))
        top_person_prob = float(np.max(in_preds[list(PERSON_APPAREL_CLASSES)]))

        # 4a. Electronic gadgets (phones, laptops, monitors, clocks)
        if gadget_prob > 0.15 or top1_idx in GADGET_CLASSES:
            return {
                "category": "CATEGORY_A",
                "is_valid_plant": False,
                "is_supported_crop": False,
                "similarity": 0.0,
                "color_stats": color_stats,
                "message": "Invalid Image Detected! Electronic device or screen detected. Please upload a crop leaf photo."
            }

        # 4b. Domestic pets & animals (Requires targeted pet prediction, not diffuse noise across 135 classes)
        if (top1_idx in DOMESTIC_PET_CLASSES and top1_prob >= 0.18) or (top_pet_prob >= 0.22):
            return {
                "category": "CATEGORY_A",
                "is_valid_plant": False,
                "is_supported_crop": False,
                "similarity": 0.0,
                "color_stats": color_stats,
                "message": "Invalid Image Detected! Animal detected. Please upload a clear image of a crop leaf."
            }

        # 4c. People & clothing (Requires genuine apparel class, puzzle class excluded)
        if (top1_idx in PERSON_APPAREL_CLASSES and top1_prob >= 0.15) or (top_person_prob >= 0.20):
            return {
                "category": "CATEGORY_A",
                "is_valid_plant": False,
                "is_supported_crop": False,
                "similarity": 0.0,
                "color_stats": color_stats,
                "message": "Invalid Image Detected! Human subject or clothing detected. Please upload a crop leaf photo."
            }

        # 4d. Vehicles & structures
        if vehicle_prob > 0.20 or top1_idx in VEHICLE_CLASSES:
            return {
                "category": "CATEGORY_A",
                "is_valid_plant": False,
                "is_supported_crop": False,
                "similarity": 0.0,
                "color_stats": color_stats,
                "message": "Invalid Image Detected! Vehicle detected. Please upload a crop leaf photo."
            }
        if structure_prob > 0.20 or top1_idx in STRUCTURE_CLASSES:
            return {
                "category": "CATEGORY_A",
                "is_valid_plant": False,
                "is_supported_crop": False,
                "similarity": 0.0,
                "color_stats": color_stats,
                "message": "Invalid Image Detected! Building or architecture detected. Please upload a crop leaf photo."
            }
    except Exception:
        # Fallback if ImageNet inference is unavailable
        pass

    # -------------------------------------------------------------
    # STAGE 5: Dual-Gate Manifold & Positive Botanical Verification
    # -------------------------------------------------------------
    features = base_feature_extractor(preprocessed_tensor, training=False).numpy()[0]
    feat_norm = np.linalg.norm(features)
    if feat_norm == 0:
        return {
            "category": "CATEGORY_A",
            "is_valid_plant": False,
            "is_supported_crop": False,
            "similarity": 0.0,
            "color_stats": color_stats,
            "message": "Invalid Image Detected! Image features could not be extracted."
        }

    normalized_feat = features / feat_norm
    if centroid is not None:
        cosine_sim = float(np.dot(normalized_feat, centroid))
    else:
        cosine_sim = 1.0

    # Gate 1: Supported Solanaceae Crop (Bell Pepper, Potato, Tomato)
    # Cosine similarity >= 0.52 indicates embedding matches the Solanaceae crop centroid.
    if cosine_sim >= SUPPORTED_CROP_SIMILARITY_THRESHOLD:
        return {
            "category": "CATEGORY_C",
            "is_valid_plant": True,
            "is_supported_crop": True,
            "similarity": round(cosine_sim, 4),
            "color_stats": color_stats,
            "message": "Supported crop leaf verified."
        }

    # Gate 2: Positive Botanical Verification for Category B (Unsupported Plants)
    # When cosine_sim < 0.52, the image does NOT match supported crops.
    # To qualify as a genuine Unsupported Plant (Category B), it MUST satisfy positive botanical evidence:
    #   1. Not a manufactured object (tableware, containers, balls, fabrics, paper)
    #   2. Presence of cellular / biological foliar edge texture (edge_ratio >= 0.010 or lap_var >= 30.0)
    #   3. Directional gradient balance (dir_ratio <= 2.8, avoiding artificial single-axis lines)
    #   4. Similarity within plausible botanical range (>= 0.31)
    #   5. Substantial foliar pixel coverage (>= 0.05)
    foliar_ratio = color_stats.get("foliar_pixel_ratio", 0.0)
    green_ratio = color_stats.get("green_pigment_ratio", 0.0)

    is_not_manufactured_object = (top1_idx not in MANUFACTURED_OBJECT_CLASSES) and (manuf_object_prob < 0.15)
    has_biological_texture = (edge_ratio >= 0.010) or (lap_var >= 30.0)
    is_directionally_natural = (dir_ratio <= 2.8)
    has_botanical_manifold = (cosine_sim >= MIN_BOTANICAL_SIMILARITY_THRESHOLD)
    has_sufficient_foliar_area = (foliar_ratio >= 0.05) or (green_ratio >= 0.05)

    is_verified_unsupported_plant = (
        is_not_manufactured_object and
        has_botanical_manifold and
        has_biological_texture and
        is_directionally_natural and
        has_sufficient_foliar_area
    )

    if is_verified_unsupported_plant:
        return {
            "category": "CATEGORY_B",
            "is_valid_plant": True,
            "is_supported_crop": False,
            "similarity": round(cosine_sim, 4),
            "color_stats": color_stats,
            "message": "Unsupported Plant Detected! This appears to be a genuine plant image, but our system currently supports only Bell Pepper, Potato, and Tomato. Please upload a supported crop leaf."
        }

    # If evidence is insufficient or object falls outside botanical criteria:
    return {
        "category": "CATEGORY_A",
        "is_valid_plant": False,
        "is_supported_crop": False,
        "similarity": round(cosine_sim, 4),
        "color_stats": color_stats,
        "message": "Invalid Image Detected! The image does not show verifiable plant foliage. Please upload a clear photo of a crop leaf."
    }


# Backward compatibility aliases
check_botanical_color_signature = check_botanical_presence
LEAF_SIMILARITY_THRESHOLD = SUPPORTED_CROP_SIMILARITY_THRESHOLD


def validate_leaf_manifold(
    preprocessed_tensor: np.ndarray,
    base_feature_extractor: Any,
    centroid: Optional[np.ndarray] = None
) -> Tuple[bool, float, str]:
    """
    Legacy helper: evaluates whether an image embedding falls within the supported crop manifold.
    """
    if centroid is None:
        if os.path.exists(CENTROID_PATH):
            centroid = np.load(CENTROID_PATH)
        else:
            return True, 1.0, "Centroid not available"
    features = base_feature_extractor(preprocessed_tensor, training=False).numpy()[0]
    feat_norm = np.linalg.norm(features)
    if feat_norm == 0:
        return False, 0.0, "Zero feature vector"
    normalized_feat = features / feat_norm
    cosine_sim = float(np.dot(normalized_feat, centroid))
    is_valid = cosine_sim >= SUPPORTED_CROP_SIMILARITY_THRESHOLD
    msg = "Valid crop leaf" if is_valid else f"Low manifold similarity: {cosine_sim:.4f}"
    return is_valid, cosine_sim, msg
