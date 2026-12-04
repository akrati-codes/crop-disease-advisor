"""
Flask REST API Backend for AgriAdvisor AI (Crop Disease Advisor).

Reuses the existing verified ML predictor, universal multi-stage leaf validator,
preprocessing helpers, and ICAR-aligned disease knowledge base from `utils/`
without duplicating or altering ML logic.
"""

import io
import json
import os
import sys
from typing import Any, Dict, List, Optional, Tuple

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

# Ensure project root is importable so root utils/, models/, and assets/ are reused directly
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from utils.disease_info import get_all_classes, get_disease_info
from utils.prediction import get_predictor

ASSETS_DIR = os.path.join(PROJECT_ROOT, "assets")
UI_ASSETS_DIR = os.path.join(ASSETS_DIR, "ui")
METRICS_DIR = os.path.join(ASSETS_DIR, "evaluation_metrics")
TEST_DATASET_DIR = os.path.join(PROJECT_ROOT, "dataset", "processed_subset", "test")
SAMPLE_IMAGES_DIR = os.path.join(ASSETS_DIR, "sample_images")

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}
ALLOWED_UI_FILES = {
    "hero_leaf.jpg",
    "pepper_crop.jpg",
    "potato_crop.jpg",
    "tomato_crop.jpg",
}
ALLOWED_METRIC_FILES = {
    "training_curves.png",
    "confusion_matrix.png",
    "confusion_matrix_normalized.png",
    "class_distribution.png",
}

# Benchmark sample catalog matching the Streamlit reference implementation
BENCHMARK_SAMPLES: List[Dict[str, str]] = [
    {"id": "potato_early_blight", "label": "Potato: Early Blight (Alternaria solani)", "class_dir": "Potato___Early_blight"},
    {"id": "potato_late_blight", "label": "Potato: Late Blight (Phytophthora infestans)", "class_dir": "Potato___Late_blight"},
    {"id": "potato_healthy", "label": "Potato: Healthy Foliage", "class_dir": "Potato___healthy"},
    {"id": "tomato_early_blight", "label": "Tomato: Early Blight (Concentric target rings)", "class_dir": "Tomato_Early_blight"},
    {"id": "tomato_late_blight", "label": "Tomato: Late Blight (Water-soaked decay)", "class_dir": "Tomato_Late_blight"},
    {"id": "tomato_bacterial_spot", "label": "Tomato: Bacterial Spot (Xanthomonas campestris)", "class_dir": "Tomato_Bacterial_spot"},
    {"id": "tomato_leaf_mold", "label": "Tomato: Leaf Mold (Passalora fulva)", "class_dir": "Tomato_Leaf_Mold"},
    {"id": "tomato_septoria", "label": "Tomato: Septoria Leaf Spot (Septoria lycopersici)", "class_dir": "Tomato_Septoria_leaf_spot"},
    {"id": "tomato_spider_mites", "label": "Tomato: Spider Mites (Tetranychus urticae)", "class_dir": "Tomato_Spider_mites_Two_spotted_spider_mite"},
    {"id": "tomato_tylcv", "label": "Tomato: Yellow Leaf Curl Virus (TYLCV)", "class_dir": "Tomato__Tomato_YellowLeaf__Curl_Virus"},
    {"id": "tomato_mosaic_virus", "label": "Tomato: Mosaic Virus (ToMV)", "class_dir": "Tomato__Tomato_mosaic_virus"},
    {"id": "tomato_healthy", "label": "Tomato: Healthy Foliage", "class_dir": "Tomato_healthy"},
    {"id": "pepper_bacterial_spot", "label": "Bell Pepper: Bacterial Spot (Xanthomonas)", "class_dir": "Pepper__bell___Bacterial_spot"},
    {"id": "pepper_healthy", "label": "Bell Pepper: Healthy Foliage", "class_dir": "Pepper__bell___healthy"},
]
SAMPLE_LOOKUP: Dict[str, Dict[str, str]] = {item["id"]: item for item in BENCHMARK_SAMPLES}


def _to_json_safe(value: Any) -> Any:
    """Recursively converts NumPy scalars/arrays into native JSON-serializable Python types."""
    if isinstance(value, dict):
        return {str(k): _to_json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_to_json_safe(v) for v in value]
    if hasattr(value, "item") and callable(value.item):
        return value.item()
    return value


def _sanitize_error_message(result: Dict[str, Any]) -> Optional[str]:
    """Strips internal file paths, object pointers, or tracebacks from user-facing messages."""
    msg = result.get("error_message")
    if not msg:
        return None
    category = result.get("category")
    if category in ("CATEGORY_A", "CATEGORY_B"):
        if "Invalid Image Detected!" in msg or "Unsupported Plant Detected!" in msg:
            return msg
        return "Invalid or corrupted image file. Please upload a clear JPG, JPEG, or PNG photo."
    if result.get("success") and not result.get("is_confident"):
        return msg
    return "Unable to process this image. Please upload a valid JPG, JPEG, or PNG leaf photo."


def _serialize_prediction(raw_result: Dict[str, Any]) -> Dict[str, Any]:
    """Formats `CropDiseasePredictor.predict` output into a clean JSON response."""
    sanitized = {k: v for k, v in raw_result.items() if k != "pil_image"}
    sanitized["error_message"] = _sanitize_error_message(sanitized)
    return _to_json_safe(sanitized)


def _get_pathology_badge(class_name: str, is_healthy: bool) -> str:
    """Maps a disease class name to the display pathology badge label."""
    if is_healthy:
        return "✅ Healthy Foliage"
    if "Virus" in class_name or "mosaic" in class_name:
        return "🧬 Viral Infection"
    if "Bacterial" in class_name:
        return "🔬 Bacterial Infection"
    if "Spider" in class_name:
        return "🕷️ Pest Infestation"
    return "🦠 Fungal Infection"



def _resolve_sample_file(sample_id: str) -> Optional[Tuple[str, str]]:
    """Resolves a whitelisted benchmark sample ID to its local sample image."""
    sample = SAMPLE_LOOKUP.get(sample_id)
    if not sample:
        return None

    sample_filename = f"sample_{sample['class_dir']}.jpg"
    sample_path = os.path.join(SAMPLE_IMAGES_DIR, sample_filename)

    if not os.path.isfile(sample_path):
        return None

    return SAMPLE_IMAGES_DIR, sample_filename

def create_app() -> Flask:
    """Application factory initializing Flask, CORS, error handlers, and REST endpoints."""
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16 MB upload cap

    CORS(
    app,
    resources={
        r"/api/*": {
            "origins": "*",
            "methods": ["GET", "POST", "OPTIONS"],
            "allow_headers": ["Content-Type"],
        }
    },
)

    # Pre-load the singleton predictor once at startup
    predictor = get_predictor()

    @app.errorhandler(413)
    def handle_file_too_large(_err):
        return jsonify({
            "success": False,
            "error_message": "Uploaded file exceeds the 16 MB size limit."
        }), 413

    @app.errorhandler(404)
    def handle_not_found(_err):
        return jsonify({"success": False, "error_message": "Requested resource not found."}), 404

    @app.errorhandler(500)
    def handle_server_error(_err):
        return jsonify({
            "success": False,
            "error_message": "An unexpected server error occurred. Please try again."
        }), 500

    @app.get("/api/health")
    def health_check():
        return jsonify({
            "status": "ok",
            "model_loaded": predictor.model is not None,
            "num_classes": len(predictor.class_indices),
            "confidence_threshold": 0.60,
        })

    @app.get("/api/metrics")
    def get_metrics():
        metrics_path = os.path.join(METRICS_DIR, "summary_metrics.json")
        if os.path.exists(metrics_path):
            with open(metrics_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            # Remove internal dataset path before returning to client
            data.pop("test_dataset_path", None)
            return jsonify(data)
        return jsonify({
            "test_accuracy": 90.98,
            "top3_accuracy": 98.93,
            "weighted_f1": 90.93,
            "macro_f1": 91.15,
            "total_test_samples": 654,
        })

    @app.get("/api/diseases")
    def list_diseases():
        diseases = []
        for cls_name in get_all_classes():
            info = get_disease_info(cls_name)
            clean_name = cls_name.replace("___", " - ").replace("__", " - ").replace("_", " ")
            diseases.append({
                "class_name": cls_name,
                "display_name": clean_name,
                "badge": _get_pathology_badge(cls_name, bool(info.get("is_healthy"))),
                "info": info,
            })
        return jsonify({"count": len(diseases), "diseases": diseases})

    @app.get("/api/samples")
    def list_samples():
        available = []
        for item in BENCHMARK_SAMPLES:
            resolved = _resolve_sample_file(item["id"])
            if resolved:
                available.append({
                    "id": item["id"],
                    "label": item["label"],
                    "class_name": item["class_dir"],
                    "image_url": f"/api/samples/{item['id']}/image",
                })
        return jsonify({"count": len(available), "samples": available})

    @app.get("/api/samples/<sample_id>/image")
    def get_sample_image(sample_id: str):
        resolved = _resolve_sample_file(sample_id)
        if not resolved:
            return jsonify({"error_message": "Sample specimen not found."}), 404
        sample_dir, filename = resolved
        return send_from_directory(sample_dir, filename)

    @app.get("/api/assets/ui/<filename>")
    def get_ui_asset(filename: str):
        if filename not in ALLOWED_UI_FILES:
            return jsonify({"error_message": "Asset not found."}), 404
        return send_from_directory(UI_ASSETS_DIR, filename)

    @app.get("/api/assets/metrics/<filename>")
    def get_metric_asset(filename: str):
        if filename not in ALLOWED_METRIC_FILES:
            return jsonify({"error_message": "Plot asset not found."}), 404
        return send_from_directory(METRICS_DIR, filename)

    @app.post("/api/predict")
    def predict_disease():
        # Path 1: Benchmark sample ID provided as JSON
        if request.is_json:
            payload = request.get_json(silent=True) or {}
            sample_id = payload.get("sample_id")
            if not isinstance(sample_id, str) or not sample_id:
                return jsonify({
                    "success": False,
                    "error_message": "A valid benchmark specimen identifier is required."
                }), 400
            resolved = _resolve_sample_file(sample_id)
            if not resolved:
                return jsonify({
                    "success": False,
                    "error_message": "Selected benchmark specimen was not found."
                }), 404
            sample_dir, filename = resolved
            sample_path = os.path.join(sample_dir, filename)
            raw_res = predictor.predict(sample_path)
            return jsonify(_serialize_prediction(raw_res))

        # Path 2: Multipart uploaded image file
        if "image" not in request.files:
            return jsonify({
                "success": False,
                "error_message": "No image file provided. Please upload a JPG, JPEG, or PNG leaf photo."
            }), 400

        file_storage = request.files["image"]
        filename = (file_storage.filename or "").strip()
        if not filename:
            return jsonify({
                "success": False,
                "error_message": "No image file selected."
            }), 400

        ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
        if ext not in ALLOWED_EXTENSIONS:
            return jsonify({
                "success": False,
                "category": "CATEGORY_A",
                "is_confident": False,
                "is_leaf": False,
                "is_supported_crop": False,
                "error_message": "Invalid file format. Please upload a JPG, JPEG, or PNG image."
            }), 400

        image_bytes = file_storage.read()
        if not image_bytes:
            return jsonify({
                "success": False,
                "category": "CATEGORY_A",
                "is_confident": False,
                "is_leaf": False,
                "is_supported_crop": False,
                "error_message": "Uploaded image file is empty."
            }), 400

        buffer = io.BytesIO(image_bytes)
        try:
            raw_res = predictor.predict(buffer)
            return jsonify(_serialize_prediction(raw_res)), 200

        except Exception as e:
            app.logger.exception("Prediction failed")
            return jsonify({
                "success": False,
                "category": "CATEGORY_A",
                "is_confident": False,
                "is_leaf": False,
                "is_supported_crop": False,
                "error_message": "Unable to process this image. Please upload a clear JPG, JPEG, or PNG leaf photo."
            }), 200
        return jsonify(_serialize_prediction(raw_res))

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
