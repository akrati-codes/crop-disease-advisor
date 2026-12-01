# 🌱 AI-Powered Crop Disease Advisor for Small Farmers

A production-grade Deep Learning and Computer Vision application designed to assist small and marginal farmers in detecting and managing crop diseases across three crops: **Bell Pepper, Potato, and Tomato**.

## 📌 Project Overview

- **Problem:** Smallholder farmers often lack access to timely plant disease diagnosis, leading to delayed interventions, misapplied pesticides, crop losses, and soil degradation.
- **Solution:** An AI-powered diagnostic platform where farmers upload a photograph of a crop leaf and receive:
  1. Predicted disease condition.
  2. Diagnostic confidence score.
  3. Top-3 differential diagnoses.
  4. Disease symptoms and pathogen information.
  5. Organic management suggestions.
  6. Chemical control guidance.
  7. Prevention techniques.
- **Safety Safeguard:** A 60% confidence threshold prevents the system from providing a diagnosis when model confidence is insufficient.

## 🏆 Key Performance Metrics (Unseen Test Set)

Evaluated on **654 separate, unseen test images** across 15 agricultural classes:

- **Test Accuracy (Top-1):** 90.98% (595 / 654 correct)
- **Top-3 Diagnostic Accuracy:** 98.93% (647 / 654 correct)
- **Weighted Precision:** 91.09%
- **Weighted Recall:** 90.98%
- **Weighted F1-Score:** 90.93%
- **Macro F1-Score:** 91.15%
- **Data Leakage Audit:** Zero duplicate images between training, validation, and test splits (MD5 and perceptual dHash verified).

## 🔍 Error Analysis & Known Limitations

1. **Tomato Target Spot Performance:** Target Spot had the weakest recall at 73.33%.
2. **Top-3 Error Recovery:** In 58 out of 59 Top-1 errors, the correct disease appeared within the Top-3 predictions.
3. **Controlled Lighting vs. Outdoor Conditions:** PlantVillage images generally have controlled backgrounds and lighting. Real-world field images may reduce prediction confidence.
4. **Low-Confidence Safety Guard:** When confidence falls below 60%, the system suppresses automated diagnosis and advises consulting an agricultural expert.
5. **Pre-Classification Validation:** Non-plant images and unsupported plant species are rejected before disease classification.

## 🌿 Supported Crops & Pathology Scope (15 Classes)

| Crop | Conditions Covered |
|---|---|
| **Bell Pepper** | Bacterial Spot, Healthy |
| **Potato** | Early Blight, Late Blight, Healthy |
| **Tomato** | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Spider Mites, Target Spot, Yellow Leaf Curl Virus, Mosaic Virus, Healthy |

## 📐 Deep Learning Architecture

The model uses **Transfer Learning** with MobileNetV2 pretrained on ImageNet.

```text
Raw Leaf Photograph (RGB)
           |
           v
Image Resizing (224 x 224)
           |
           v
MobileNetV2 Normalization [-1, 1]
           |
           v
Pretrained MobileNetV2 Base (Frozen)
           |
           v
Global Average Pooling 2D
           |
           v
Dense Feature Layer (256 units + ReLU)
           |
           v
Batch Normalization + Dropout (0.3)
           |
           v
Dense Softmax Output Layer (15 Classes)
```

- **Total Parameters:** 2,590,799
- **Trainable Parameters:** 332,303
- **Non-Trainable Parameters:** 2,258,496

## 📂 Project Structure

```text
Crop_Diesease_Advisor/
|
├── dataset/
├── models/
├── utils/
│   ├── preprocessing.py
│   ├── prediction.py
│   └── disease_info.py
├── assets/
│   └── evaluation_metrics/
├── app.py
├── train_model.py
├── evaluate_model.py
├── test_backend.py
├── requirements.txt
└── README.md
```

## 🛠️ Technology Stack

- **Programming Language:** Python
- **Deep Learning:** TensorFlow / Keras
- **Computer Vision:** OpenCV
- **Model Architecture:** MobileNetV2
- **Dataset:** PlantVillage
- **Frontend:** Streamlit
- **Data Processing:** NumPy, Pandas

## 🚀 How to Run the Application Locally

### 1. Activate Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run Backend Tests

```powershell
python test_backend.py
```

### 4. Launch Streamlit Application

```powershell
streamlit run app.py
```

Open your browser at:

```text
http://localhost:8501
```

## 🛡️ Disclaimer

This system is an AI-powered educational and preliminary advisory tool. Its predictions should not replace professional diagnosis by plant pathologists or local agricultural extension officers. Always follow local pesticide regulations and product safety instructions.
