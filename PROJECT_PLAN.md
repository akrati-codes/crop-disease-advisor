# AI-Powered Crop Disease Advisor - Development Roadmap & Milestone Plan

## 1. Project Overview
- **Project Title:** AI-Powered Crop Disease Advisor for Small Farmers
- **Target Audience:** Small and marginal farmers in India, extension workers, and agricultural students.
- **Goal:** Provide rapid, accessible leaf-disease diagnosis, confidence scores, symptoms, organic & chemical management guidance, and prevention tips using Deep Learning.
- **Model Architecture:** Transfer Learning with MobileNetV2 (ImageNet weights) + Custom Dense Classification Head.
- **Frontend / Backend:** Streamlit interactive web application.
- **Target Deadline:** Early December 2026.

---

## 2. Technology Stack & Environment Verification
- **Python Version:** 3.11.9 (64-bit AMD64)
- **Deep Learning:** TensorFlow 2.21.0 / Keras 3.15.1
- **Computer Vision:** OpenCV 5.0.0.93, Pillow 13.0.0
- **Machine Learning & Evaluation:** Scikit-Learn 1.9.1, Scipy 1.17.1
- **Visualization:** Matplotlib 3.11.2, Pandas 3.1.1
- **Web App:** Streamlit 1.67.0
- **Hardware Mode:** Native Windows CPU execution (oneDNN optimizations enabled).

---

## 3. High-Level Architecture
```
+--------------------------------------------------------+
|                     Farmer / User                      |
+--------------------------------------------------------+
                           |
                           v  (Uploads Leaf Photo)
+--------------------------------------------------------+
|                 Streamlit Web Application              |
|        (UI/UX themed with green/earthy palette)        |
+--------------------------------------------------------+
                           |
                           v  (Raw Image validation & RGB)
+--------------------------------------------------------+
|               Image Preprocessing Pipeline             |
|   (Resize 224x224, mobilenet_v2.preprocess_input [-1,1])
+--------------------------------------------------------+
                           |
                           v  (Normalized Tensor [1, 224, 224, 3])
+--------------------------------------------------------+
|             MobileNetV2 Transfer Learning Model         |
|  Pretrained Base (Frozen/Fine-tuned) + GlobalAvgPool   |
|        + Dropout (0.2-0.3) + Dense Softmax Output      |
+--------------------------------------------------------+
                           |
                           v  (Probabilities & Confidence)
+--------------------------------------------------------+
|             Prediction & Decision Engine               |
|      - Confidence Threshold Check (e.g. > 60%)         |
|      - Top-1 and Top-3 Class Rankings                  |
+--------------------------------------------------------+
                           |
                           v  (Class Key Lookup)
+--------------------------------------------------------+
|            Disease Advisory & Knowledge Base           |
|  - Crop Name & Disease Scientific/Common Name          |
|  - Symptoms Description                                |
|  - Organic Treatments (Bio-pesticides, Neem oil, etc.) |
|  - Chemical Management (Responsible, compliant guides) |
|  - Prevention & Best Cultural Practices                |
+--------------------------------------------------------+
                           |
                           v  (Interactive Farmer-Friendly Output)
+--------------------------------------------------------+
|                 Final Advisory Report UI               |
+--------------------------------------------------------+
```

---

## 4. 15-Day Milestone Roadmap & Progress Checklist

| Day | Milestone Focus | Description | Status |
|:---:|:---|:---|:---:|
| **Day 1** | **Inspection & Planning** | Inspect existing workspace, verify Python `.venv` packages, define architecture, create `PROJECT_PLAN.md` and project structure. | Completed |
| **Day 2** | **Dataset Collection** | Download/Extract PlantVillage dataset. Verify license, structure, image formats. | In Progress |
| **Day 3** | **Data Understanding & EDA** | Count samples per class, inspect resolution, identify imbalance, generate distribution charts & sample previews. | Pending |
| **Day 4** | **Data Preprocessing & Splitting** | Build robust pipeline (stratified 70% train / 15% val / 15% test split), resize to 224x224, MobileNetV2 normalizer. | Pending |
| **Day 5** | **Data Augmentation** | Augment training set (flips, slight rotations, zoom) without altering validation/test sets to prevent data leakage. | Pending |
| **Day 6** | **MobileNetV2 Model Architecture** | Build transfer learning model with MobileNetV2 base (ImageNet weights), GlobalAveragePooling2D, Dropout, Dense Softmax. | Pending |
| **Day 7** | **Model Training Pipeline** | Train with Adam optimizer, Categorical Crossentropy, EarlyStopping, and ReduceLROnPlateau. Save checkpoints. | Pending |
| **Day 8** | **Model Evaluation & Metrics** | Evaluate on test set: Confusion Matrix, Classification Report (Precision, Recall, F1), Accuracy & Loss curves. | Pending |
| **Day 9** | **Model Optimization & Export** | Fine-tune top layers if beneficial, evaluate improvement, export production model (`crop_disease_model.keras`). | Pending |
| **Day 10** | **Prediction Engine** | Build `utils/prediction.py` with validation, preprocessing, top-3 confidence calculation, and low-confidence thresholding. | Pending |
| **Day 11** | **Disease Advisory Database** | Build `utils/disease_info.py` covering symptoms, causes, organic control, safe chemical management, and prevention from ICAR/extension references. | Pending |
| **Day 12** | **Streamlit UI Development** | Develop `app.py` with modern agricultural theme, multi-tab/multi-page layout (Home, Detection, Advisory, About, Disclaimer). | Pending |
| **Day 13** | **End-to-End System Testing** | Test edge cases (invalid files, non-leaf photos, low confidence, blur, UI responsiveness), fix bugs. | Pending |
| **Day 14** | **Deployment & Git Repository** | Prepare `requirements.txt`, clean `.gitignore`, documentation, screenshots, and Streamlit Community Cloud readiness. | Pending |
| **Day 15** | **Student Guide & Viva Defense** | Author `STUDENT_GUIDE.md` and `VIVA_QUESTIONS.md` (30+ questions with clear answers for college viva). | Pending |

---

## 5. Folder Structure Specification
```
Crop_Diesease_Advisor/
│
├── dataset/                    # PlantVillage dataset storage (raw & structured splits)
│   ├── raw/
│   ├── train/
│   ├── val/
│   └── test/
│
├── notebooks/                  # Interactive experimentation & demonstration
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_model_evaluation.ipynb
│
├── models/                     # Saved model artifacts & training history
│   ├── crop_disease_model.keras
│   └── class_indices.json
│
├── utils/                      # Modular backend Python utilities
│   ├── __init__.py
│   ├── preprocessing.py        # Image resizing, loading, tensor normalization
│   ├── prediction.py           # Inference engine, top-k ranking, confidence filtering
│   └── disease_info.py         # Agricultural advisory database (ICAR/agri-extension compliant)
│
├── assets/                     # Visual assets, evaluation graphs, UI badges
│   ├── sample_images/
│   ├── evaluation_metrics/
│   └── banner.png
│
├── app.py                      # Main Streamlit web application
├── check_setup.py              # Environment sanity check script
├── requirements.txt            # Locked package dependencies
├── README.md                   # Project documentation & execution instructions
├── PROJECT_PLAN.md             # Development roadmap & tracking (this file)
├── STUDENT_GUIDE.md            # Deep learning concepts explanation for college presentation
├── VIVA_QUESTIONS.md           # 30+ faculty viva questions & detailed answers
└── .gitignore                  # Git ignore rules for virtual env, datasets, large checkpoints
```

---

## 6. Key Constraints & Design Principles
1. **Honesty & Integrity:** Zero fabrication of metrics, training curves, or statistics. All numbers come from real test evaluation.
2. **Accessible for Farmers:** Interface uses clean visual cards, high-contrast text, clear step-by-step guidance, and distinct organic vs. chemical solutions.
3. **Low-Confidence Safeguard:** If prediction confidence < 60%, the system refuses to guess wildly and politely instructs the user to take a clearer photo or consult an extension officer.
4. **Student-Centric Clarity:** Code is heavily commented and structured modularly, enabling smooth defense in academic viva presentations.
