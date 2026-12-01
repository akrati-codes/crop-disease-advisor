"""
Verification Script for AI-Powered Crop Disease Advisor.
Validates the Tri-State Image Categorization System:
  - Category A: Non-Plant Images (notebook, phone, person, cat) -> Invalid Image Rejection
  - Category B: Unsupported Plant Images (Champa, Plumeria, Rose, Neem, Tulsi) -> Unsupported Plant Warning
  - Category C: Supported Crop Specimens (Tomato, Potato, Pepper) -> Deep Pathology Classification
"""

import os
import sys
from utils.prediction import get_predictor

def run_all_validation_tests():
    predictor = get_predictor()
    print("=" * 70)
    print("AI-POWERED CROP DISEASE ADVISOR - COMPREHENSIVE VALIDATION SUITE")
    print("=" * 70)

    # -------------------------------------------------------------
    # 1. CATEGORY A: NON-PLANT IMAGES
    # -------------------------------------------------------------
    print("\n[TEST SET 1] CATEGORY A: NON-PLANT SAMPLES (Must Reject as Invalid)")
    cat_a_samples = [
        ("Notebook Photograph", os.path.join("assets", "non_leaf_tests", "notebook.jpg")),
        ("Mobile Phone Photograph", os.path.join("assets", "non_leaf_tests", "phone.jpg")),
        ("Person Photograph", os.path.join("assets", "non_leaf_tests", "person.jpg")),
        ("Animal Photograph", os.path.join("assets", "non_leaf_tests", "cat.jpg"))
    ]

    for name, path in cat_a_samples:
        assert os.path.exists(path), f"Sample not found: {path}"
        res = predictor.predict(path)
        cat = res.get("category")
        success = res.get("success")
        msg = res.get("error_message", "")
        print(f" -> {name:25} | Category: {cat:10} | Success: {str(success):5} | Msg: '{msg[:60]}...'")

        assert success is False, f"Expected {name} to be rejected!"
        assert cat == "CATEGORY_A", f"Expected CATEGORY_A for {name}, got {cat}"
        assert "Invalid Image Detected" in msg, f"Expected 'Invalid Image Detected' in message for {name}"

    print(">>> All Category A (Non-Plant) tests PASSED! Correctly rejected as invalid.\n")

    # -------------------------------------------------------------
    # 2. CATEGORY B: UNSUPPORTED PLANT IMAGES
    # -------------------------------------------------------------
    print("[TEST SET 2] CATEGORY B: UNSUPPORTED PLANT SAMPLES (Must Warn as Unsupported Plant)")
    cat_b_samples = [
        ("Champa / Plumeria Leaf 1", os.path.join("assets", "unsupported_plant_tests", "champa_leaf.jpg")),
        ("Champa / Plumeria Leaf 2", os.path.join("assets", "unsupported_plant_tests", "plumeria_champa.jpg")),
        ("Rose Leaf Specimen", os.path.join("assets", "unsupported_plant_tests", "rose_leaf.jpg")),
        ("Neem Leaf Specimen", os.path.join("assets", "unsupported_plant_tests", "neem.jpg")),
        ("Tulsi Leaf Specimen", os.path.join("assets", "unsupported_plant_tests", "tulsi_leaf.jpg"))
    ]

    for name, path in cat_b_samples:
        assert os.path.exists(path), f"Sample not found: {path}"
        res = predictor.predict(path)
        cat = res.get("category")
        success = res.get("success")
        is_leaf = res.get("is_leaf")
        sim = res.get("leaf_similarity", 0.0)
        msg = res.get("error_message", "")
        print(f" -> {name:25} | Category: {cat:10} | Is Leaf: {str(is_leaf):5} | Sim: {sim:.4f} | Msg: '{msg[:60]}...'")

        assert success is False, f"Expected {name} to not proceed to disease classification!"
        assert cat == "CATEGORY_B", f"Expected CATEGORY_B for {name}, got {cat}"
        assert is_leaf is True, f"Expected is_leaf=True for genuine plant {name}"
        assert "Unsupported Plant Detected" in msg, f"Expected 'Unsupported Plant Detected' in message for {name}"

    print(">>> All Category B (Unsupported Plants) tests PASSED! Correctly identified as genuine but unsupported.\n")

    # -------------------------------------------------------------
    # 3. CATEGORY C: SUPPORTED CROP SPECIMENS
    # -------------------------------------------------------------
    print("[TEST SET 3] CATEGORY C: SUPPORTED CROP SPECIMENS (Must Classify Pathology)")

    # 1. Tomato Healthy
    th_dir = r"dataset/processed_subset/test/Tomato_healthy"
    p_th = os.path.join(th_dir, os.listdir(th_dir)[0])

    # 2. Tomato Early Blight
    teb_dir = r"dataset/processed_subset/test/Tomato_Early_blight"
    p_teb = os.path.join(teb_dir, "01f87f04-ff38-4aba-b7d1-587aa06e5282___RS_Erly.B 7851.JPG")
    if not os.path.exists(p_teb):
        p_teb = os.path.join(teb_dir, os.listdir(teb_dir)[0])

    # 3. Potato Late Blight
    plb_dir = r"dataset/processed_subset/test/Potato___Late_blight"
    p_plb = os.path.join(plb_dir, os.listdir(plb_dir)[0])

    # 4. Bell Pepper Healthy
    bph_dir = r"dataset/processed_subset/test/Pepper__bell___healthy"
    p_bph = os.path.join(bph_dir, os.listdir(bph_dir)[0])

    cat_c_samples = [
        ("Tomato Healthy", p_th, "healthy"),
        ("Tomato Early Blight", p_teb, "Early blight"),
        ("Potato Late Blight", p_plb, "Late blight"),
        ("Bell Pepper Healthy", p_bph, "healthy")
    ]

    for name, path, expected_phrase in cat_c_samples:
        assert os.path.exists(path), f"Crop specimen not found: {path}"
        res = predictor.predict(path)
        cat = res.get("category")
        success = res.get("success")
        sim = res.get("leaf_similarity", 0.0)
        top = res.get("top_prediction", {})
        diag = top.get("display_name", "")
        conf = top.get("confidence_percentage", 0.0)
        advisory = res.get("advisory", {})
        condition = advisory.get("condition", "")

        print(f" -> {name:22} | Category: {cat:10} | Sim: {sim:.4f} | Diag: '{diag}' ({conf:.2f}%)")

        assert success is True, f"Expected {name} to succeed in inference!"
        assert cat == "CATEGORY_C", f"Expected CATEGORY_C for {name}, got {cat}"
        assert expected_phrase.lower() in diag.lower(), f"Expected '{expected_phrase}' in diagnosis '{diag}'"

    print(">>> All Category C (Supported Crops) tests PASSED! Pathology inference fully accurate.\n")

    print("=" * 70)
    print("ALL 3-TIER VALIDATION TESTS PASSED SUCCESSFULLY!")
    print("=" * 70)

if __name__ == "__main__":
    run_all_validation_tests()
