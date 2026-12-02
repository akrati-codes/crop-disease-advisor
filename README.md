# 🌱 AI-Powered Crop Disease Advisor for Small Farmers

An AI-powered crop leaf disease detection web application designed to help small and marginal farmers identify common diseases in **Bell Pepper, Potato, and Tomato** leaves.

The active web application uses a **React + Vite frontend** and a **Flask REST API backend**, powered by a previously trained **MobileNetV2** image-classification model. The project focuses on leaf-image disease detection; crop-yield prediction and general crop recommendation are outside the current scope.

> **Project status:** The frontend production build has been verified locally. Public deployment is not yet confirmed. See [Deployment readiness](#-deployment-readiness) before deploying.

---

## ✨ Features

- Upload a leaf photograph in JPG, JPEG, or PNG format.
- Receive a predicted disease/healthy class, confidence score, and Top-3 predictions.
- View disease information, pathogen details, and available management guidance.
- Validate an image before disease classification:
  - **Category A — Invalid/non-plant image:** rejected.
  - **Category B — Unsupported plant:** genuine plant images outside the supported crop scope are rejected.
  - **Category C — Supported crop leaf:** proceeds to disease classification.
- Apply a **60% confidence safety threshold**. When confidence is below 60%, the result is treated as inconclusive and automated treatment guidance is withheld.
- View model evaluation metrics and supported disease classes.

## 🌿 Supported crops and classes

The classifier contains 15 classes:

| Crop | Classes |
|---|---|
| Bell Pepper | Bacterial Spot, Healthy |
| Potato | Early Blight, Late Blight, Healthy |
| Tomato | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Spider Mites, Yellow Leaf Curl Virus, Mosaic Virus, Healthy |

The model is trained for **leaf photographs** of these supported crops. It is not validated for fruit, stem, or root disease detection.

## 📊 Model evaluation

The model was evaluated on a separate, unseen test set of **654 images**.

| Metric | Result |
|---|---:|
| Top-1 accuracy | **90.98%** (595/654) |
| Top-3 accuracy | **98.93%** (647/654) |
| Macro precision | 91.37% |
| Macro recall | 91.13% |
| Macro F1-score | **91.15%** |
| Weighted precision | 91.09% |
| Weighted recall | 90.98% |
| Weighted F1-score | 90.93% |

### Evaluation notes

- The train, validation, and test splits were audited for duplicate and near-duplicate images; the recorded audit found no cross-split duplicates.
- Of the 59 Top-1 errors, the correct class appeared in the Top-3 predictions for **52 cases**.
- Tomato Target Spot had the weakest class recall at **73.33%**.
- PlantVillage images often have relatively controlled backgrounds and lighting. Real-world field photographs, shadows, glare, and unusual angles may reduce confidence.

These figures describe the evaluated test set; they are not a guarantee of accuracy on every field photograph.

## 🧠 Model and safety workflow

The disease classifier uses transfer learning with **MobileNetV2 pretrained on ImageNet**, followed by a custom classification head.

High-level workflow:

1. User uploads a leaf photograph.
2. The backend checks the file and validates whether it is a plant image and whether it belongs to a supported crop.
3. Supported leaf images are resized and preprocessed for MobileNetV2.
4. The model returns class probabilities and the Top-3 predictions.
5. If the highest confidence is below 60%, the application displays an inconclusive result and withholds automated treatment guidance.
6. For sufficiently confident predictions, the application displays the associated disease information and advisory content.

The safety threshold is a software safeguard, not a clinical or agricultural certification. Users should confirm treatment decisions with a qualified agricultural expert and follow local product-label instructions.

## 🏗️ Application architecture

```text
                 User
                  |
                  v
        React + Vite Frontend
             (frontend/)
                  |
             HTTP / JSON
                  |
                  v
          Flask REST API
            (backend/)
                  |
          +-------+--------+
          |       |        |
          v       v        v
       Predictor Validator Disease
          |                  info
          v
      MobileNetV2
       .keras model
```

### Technology stack

| Layer | Technology |
|---|---|
| Frontend | React 18, Vite 5, JavaScript, CSS |
| Backend | Python, Flask, Flask-CORS |
| Deep learning | TensorFlow / Keras, MobileNetV2 |
| Image processing | OpenCV, Pillow, NumPy |
| ML utilities | scikit-learn |
| Dataset | PlantVillage-derived dataset |

The repository also retains the earlier root-level Streamlit `app.py` as a legacy/reference application. The current split web-app architecture is the React frontend with the Flask API in `backend/app.py`.

## 📁 Project structure

```text
Crop_Diesease_Advisor/
├── assets/
│   ├── evaluation_metrics/
│   └── ui/
├── backend/
│   ├── app.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   ├── components/
│   │   └── pages/
│   ├── package.json
│   └── vite.config.js
├── models/
│   ├── class_indices.json
│   ├── leaf_feature_centroid.npy
│   └── crop_disease_model.keras  # required at runtime; not committed
├── utils/
│   ├── disease_info.py
│   ├── leaf_validator.py
│   ├── prediction.py
│   └── preprocessing.py
├── app.py                         # legacy Streamlit entry point
├── evaluate_model.py
├── test_backend.py
├── train_model.py
├── verify_validation.py
├── README.md
└── .gitignore
```

Some local-only files and directories are intentionally excluded from Git, including the virtual environment, dataset, trained `.keras` weights, frontend dependencies, and build output. The exact files present in a checkout may therefore differ from this illustrative structure.

## ⚙️ Run locally

Open **two terminals** from the project root.

### 1. Create and activate the Python environment

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install backend dependencies

```powershell
pip install -r backend/requirements.txt
```

### 3. Start the Flask backend

From the project root:

```powershell
python backend/app.py
```

The backend runs locally at:

```text
http://127.0.0.1:5000
```

Health check:

```text
http://127.0.0.1:5000/api/health
```

### 4. Install and start the frontend

In a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the Vite development URL:

```text
http://127.0.0.1:5173
```

The Vite development server proxies `/api` requests to the local Flask server at `http://127.0.0.1:5000`.

### 5. Build the frontend for production

From the `frontend/` directory:

```powershell
npm run build
```

The production files are generated in `frontend/dist/`.

The frontend build was successfully run locally on December 2, 2026. A successful frontend build does not by itself verify the deployed backend, model loading, or end-to-end prediction flow.

## 🔌 Backend API

The Flask backend currently defines these endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Backend/model health and class count |
| GET | `/api/metrics` | Evaluation metrics |
| GET | `/api/diseases` | Supported disease classes and information |
| GET | `/api/samples` | Available benchmark sample metadata |
| GET | `/api/samples/<sample_id>/image` | Benchmark sample image |
| GET | `/api/assets/ui/<filename>` | Approved UI image assets |
| GET | `/api/assets/metrics/<filename>` | Approved evaluation plot assets |
| POST | `/api/predict` | Predict from an uploaded image or benchmark sample ID |

For an uploaded image, send a multipart form-data request with the field name `image`. The API accepts JPG, JPEG, and PNG uploads and enforces a 16 MB request limit.

## ☁️ Deployment readiness

The intended hosting arrangement is:

- **Vercel:** React + Vite frontend (`frontend/`).
- **Render:** Flask API backend (`backend/`), with access to the shared project-level `utils/`, `models/`, and required `assets/`.

**This is the planned architecture, not a statement that the application is already deployed.** The following items must be addressed and tested before a production deployment:

1. **Model artifact availability:** `utils/prediction.py` loads `models/crop_disease_model.keras` and `models/class_indices.json`. The `.keras` model is excluded from Git, so it must be made available to the backend through an appropriate deployment artifact or secure model-storage download. Do not assume Render can load a model file that is not present.
2. **Validation artifact availability:** the validator also relies on the project’s model/validation assets, including `models/leaf_feature_centroid.npy`. Confirm all required runtime artifacts are present in the deployed backend.
3. **Benchmark sample data:** the API’s `/api/samples` routes read from `dataset/processed_subset/test`. The dataset is excluded from Git. Either provide the required sample data to the backend or disable/remove the benchmark-sample feature in production.
4. **Production CORS:** the current Flask CORS allowlist contains localhost Vite origins. Add the actual deployed Vercel origin through a production-safe configuration before browser requests are expected to work.
5. **Production API URL:** the frontend currently calls relative `/api/...` paths, while `vite.config.js` provides a proxy only for local development. Configure production API routing (for example, a Vercel rewrite to the Render API) or update the frontend API client to use a production API base URL.
6. **Production server:** use a production WSGI server for Flask rather than Flask’s development server. Add the chosen server dependency to the backend requirements and configure the Render start command accordingly.
7. **End-to-end verification:** after deployment, test `/api/health`, disease/metrics loading, image upload, Category A/B rejection, a supported leaf prediction, and the below-60% safety path.

Do not publish secrets, credentials, local environment files, virtual environments, datasets, or large model files directly in the repository.

## ⚠️ Limitations and responsible use

- The classifier supports only the 15 listed classes across Bell Pepper, Potato, and Tomato.
- A photograph outside the supported crop scope should be rejected rather than interpreted as one of the supported diseases.
- Field lighting, shadows, image quality, and differences between PlantVillage images and real farm conditions can affect predictions.
- Tomato Target Spot is a comparatively weaker class in the evaluated test set.
- The application is an educational and preliminary decision-support tool. It does not replace diagnosis by a qualified plant pathologist or agricultural extension officer.
- Always follow local agricultural guidance and the pesticide/fungicide product label. Do not apply a treatment solely on the basis of an AI prediction.

## 📚 Dataset and references

The model was developed using the PlantVillage leaf-image dataset. Evaluation reports and plots are maintained under `assets/evaluation_metrics/` where included in the repository.

## 📄 License

No license is specified here. Add a license only after deciding which license you want to apply to this project.
