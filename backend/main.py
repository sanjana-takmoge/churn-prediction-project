import os
import joblib
import pandas as pd
from fastapi import FastAPI

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "ml", "model", "churn_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "ml", "model", "encoders.pkl")

# ✅ Load once
model = joblib.load(MODEL_PATH)
encoders = joblib.load(ENCODER_PATH)

@app.get("/")
def home():
    return {"message": "Churn Prediction API is running"}

@app.post("/predict")
def predict(data: dict):
    df = pd.DataFrame([data])

    CATEGORICAL_COLS = ["state", "international_plan", "voice_mail_plan"]

    for col in CATEGORICAL_COLS:
        df[col] = encoders[col].transform(df[col])

    # ✅ THIS MUST COME BEFORE RETURN
    prediction = model.predict(df)[0]

    return {"churn_prediction": int(prediction)}
