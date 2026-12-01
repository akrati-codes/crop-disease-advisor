"""
Backend Unit Test Script for AI-Powered Crop Disease Advisor.
Tests predictor loading, all 15 classes in disease_info, sample prediction,
invalid file rejection, and low-confidence handling.
"""

import os
import io
from PIL import Image
from utils.prediction import get_predictor
from utils.disease_info import get_all_classes, get_disease_info

print("1. Testing Predictor initialization...")
predictor = get_predictor()
print("Predictor loaded successfully!")

print("\n2. Testing all 15 classes in disease_info...")
all_classes = get_all_classes()
assert len(all_classes) == 15, f"Expected 15 classes, got {len(all_classes)}"
for cls in all_classes:
    info = get_disease_info(cls)
    assert 'symptoms' in info and len(info['symptoms']) > 0
    assert 'organic_management' in info and len(info['organic_management']) > 0
    assert 'chemical_management' in info and len(info['chemical_management']) > 0
print(f"All {len(all_classes)} classes verified successfully in knowledge base!")

print("\n3. Testing prediction on valid test leaf...")
sample_dir = r"dataset\processed_subset\test\Tomato_Early_blight"
sample_img = os.path.join(sample_dir, os.listdir(sample_dir)[0])
res = predictor.predict(sample_img)
assert res['success'] is True
top = res['top_prediction']
print(f"Prediction on: {sample_img}")
print(f"Predicted Disease: {top['display_name']} ({top['confidence_percentage']}%)")
print(f"Safety status: {'CONFIDENT' if res['is_confident'] else 'LOW CONFIDENCE'}")
print("Top 3 Predictions:")
for item in res['top3_predictions']:
    print(f"  {item['rank']}. {item['display_name']} -> {item['confidence_percentage']}%")

print("\n4. Testing invalid file handling...")
fake_bytes = io.BytesIO(b"CORRUPTED_NON_IMAGE_DATA_12345")
res_invalid = predictor.predict(fake_bytes)
assert res_invalid['success'] is False
print("Invalid image correctly rejected with message:", res_invalid['error_message'])

print("\n5. Testing invalid non-leaf image rejection (uniform gray blank image)...")
blank_img = Image.new('RGB', (224, 224), color=(128, 128, 128))
blank_io = io.BytesIO()
blank_img.save(blank_io, format='JPEG')
blank_io.seek(0)
res_blank = predictor.predict(blank_io)
print(f"Blank image test -> success={res_blank['success']}, is_leaf={res_blank.get('is_leaf')}")
print(f"Safety guard triggered: {res_blank.get('error_message')}")
assert res_blank['success'] is False
assert 'Invalid Image Detected' in res_blank['error_message']

print("\n" + "="*50)
print("SUCCESS: ALL BACKEND UNIT TESTS COMPLETED AND VERIFIED!")
print("="*50)
