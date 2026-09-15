# AI-Powered Crop Disease Advisor for Small Farmers

Small farmers often don't have easy access to plant experts, so crop diseases go unnoticed until it's too late causing crop damage, yield loss, and overuse of pesticides. This project is a simple web/mobile app where a farmer uploads a photo of a leaf and instantly gets the disease name, a confidence score, treatment suggestions (organic + chemical), and prevention tips.

## Tech Stack
- **Machine Learning:** Python, TensorFlow/PyTorch, OpenCV
- **Model:** CNN using transfer learning (MobileNetV2 / EfficientNet), trained on the PlantVillage dataset
- **Backend:** Flask / FastAPI (REST API)
- **Frontend:** React (web) or Flutter (mobile)
- **Storage:** Firebase / SQLite
- **Deployment:** Render / Heroku
