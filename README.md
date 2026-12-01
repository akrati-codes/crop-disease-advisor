# 🌱 AI-Powered Crop Disease Advisor for Small Farmers

A production-grade Deep Learning and Computer Vision application designed to assist small and marginal farmers in detecting and managing crop diseases across high-value horticultural crops: **Bell Pepper, Potato, and Tomato**.

---

## 📌 Project Overview
- **Problem:** Smallholder farmers often lack access to timely plant pathology diagnosis, leading to delayed interventions, misapplied chemical pesticides, severe yield loss, and soil degradation.
- **Solution:** An accessible, AI-powered diagnostic platform where farmers upload a photograph of an affected crop leaf and instantly receive:
  1. Predicted disease condition.
  2. Diagnostic certainty / confidence score.
  3. Top-3 differential diagnoses.
  4. Pathogen profile and morphological symptoms.
  5. Eco-friendly organic management solutions.
  6. Responsible, compliant chemical control protocols.
  7. Long-term cultural prevention techniques.
- **Safety Safeguard:** Incorporates a strict **60% confidence threshold**—refusing to guess blindly if image clarity is insufficient or if the leaf disease is outside the indexed domain.

---

## 🏆 Key Performance Metrics (Unseen Test Set)
Evaluated on **654 separate, unseen test images** across 15 agricultural classes:
- **Test Accuracy (Top-1):** `90.98%` (595 / 654 correct)
- **Top-3 Diagnostic Accuracy:** `98.93%` (647 / 654 correct)
- **Weighted Precision:** `91.09%`
- **Weighted Recall:** `90.98%`
- **Weighted F1-Score:** `90.93%`
- **Macro F1-Score:** `91.15%`
- **Data Leakage & Duplicate Audit:** 0 duplicate images between Train, Val, and Test splits (MD5 and perceptual dHash verified).

---

## 🔍 Error Analysis & Known Limitations

1. **Tomato Target Spot Performance (73.33% Accuracy):**
   - *Target Spot (Corynespora cassiicola)* accounted for 12 of the 59 Top-1 errors (accuracy: 73.33%).
   - In 11 of those 12 cases, the true pathology was present in the Top-2 or Top-3 predictions.
   - *Biological Reason:* Early-stage Target Spot lesions visually mimic *Early Blight (Alternaria solani)* and *Two-Spotted Spider Mite* damage—producing circular brown necrotic rings with yellow chlorotic halos.
2. **Top-3 Error Recovery:**
   - In **58 out of 59 Top-1 errors (98.31%)**, the true pathology was captured within the model's Top-3 predictions.
   - Only 7 test specimens out of 654 failed to have their true pathology in the top 3 guesses.
3. **Controlled Lighting vs. Outdoor Field Conditions:**
   - The PlantVillage dataset features leaves photographed on neutral, flat backgrounds under diffused indoor lighting. Field photos taken under intense direct sunlight, complex soil/foliage backgrounds, or heavy leaf shadows may experience reduced diagnostic confidence.
4. **Clinical Low-Confidence Safety Guard (60% Threshold):**
   - When diagnostic confidence falls below 60%, the system deliberately suppresses automated pesticide and chemical recommendations, instructing the farmer to consult an extension officer or Krishi Vigyan Kendra (KVK).
5. **Pre-Classification Validation:**
   - Non-plant images (notebooks, mobile phones, animals, people) and unsupported plants (Champa, Rose, Neem, Tulsi) are rejected before reaching the pathology classifier.

---

## 🌿 Supported Crops & Pathology Scope (15 Classes)
| Crop | Conditions Covered |
| :--- | :--- |
| **Bell Pepper (Capsicum annuum)** | Bacterial Spot, Healthy Foliage |
| **Potato (Solanum tuberosum)** | Early Blight, Late Blight, Healthy Foliage |
| **Tomato (Solanum lycopersicum)** | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Two-Spotted Spider Mites, Target Spot, Yellow Leaf Curl Virus (TYLCV), Mosaic Virus (ToMV), Healthy Foliage |

---

## 📐 Deep Learning Architecture
The model leverages **Transfer Learning** using MobileNetV2 pretrained on ImageNet:
```
Raw Leaf Photograph (RGB)
           │
           ▼
Image Resizing (224 × 224)
           │
           ▼
MobileNetV2 Normalization (Scale to [-1, 1])
           │
           ▼
Pretrained MobileNetV2 Base (ImageNet Weights, Frozen)
(Extracts 1,280 rich visual feature embeddings)
           │
           ▼
Global Average Pooling 2D
           │
           ▼
Dense Feature Layer (256 units + ReLU Activation)
           │
           ▼
Batch Normalization + Dropout (0.3)
           │
           ▼
Dense Softmax Output Layer (15 Agricultural Classes)
```
- **Total Parameters:** 2,590,799
- **Trainable Parameters:** 332,303 (1.27 MB)
- **Non-Trainable Base:** 2,258,496 (8.62 MB)

---

## 📂 Project Structure
```
Crop_Diesease_Advisor/
│
├── dataset/                        # PlantVillage curated dataset
│   └── processed_subset/           # Stratified train (70%), val (15%), test (15%)
│
├── models/                         # Trained model artifacts
│   ├── crop_disease_model.keras    # Production end-to-end Keras model
│   └── class_indices.json          # Class index mapping
│
├── utils/                          # Reusable modular backend
│   ├── __init__.py
│   ├── preprocessing.py            # Image validation, RGB conversion, 224x224 resizing
│   ├── prediction.py               # Inference engine, top-k ranking, safety threshold
│   └── disease_info.py             # ICAR & extension-aligned agronomic knowledge base
│
├── assets/                         # Visual assets & evaluation plots
│   ├── evaluation_metrics/         # Confusion matrix, training curves, metrics JSON
│   └── sample_images/              # Curated samples for testing
│
├── app.py                          # Premium Streamlit web application
├── train_model.py                  # Reproducible model training pipeline
├── evaluate_model.py               # Test set evaluation and metrics generator
├── test_backend.py                 # Automated unit test suite
├── requirements.txt                # Locked package dependencies
└── README.md                       # Project documentation (this file)
```

---

## 🚀 How to Run the Application Locally

### 1. Activate Environment
Ensure you are in the project folder and activate your virtual environment:
```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

### 2. Verify Backend Sanity
Run the automated test suite to confirm model weights, class mappings, and inference pipelines:
```powershell
python test_backend.py
```

### 3. Launch Streamlit Web Dashboard
Launch the interactive web application:
```powershell
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

---

## 🛡️ Agricultural & Clinical Disclaimer
This system is developed as an AI-powered educational and preliminary advisory aid. Predictions should not replace on-site clinical confirmation by plant pathologists or local extension officers (e.g., Krishi Vigyan Kendra - KVK). Always follow local pesticide regulations and container safety labels.
