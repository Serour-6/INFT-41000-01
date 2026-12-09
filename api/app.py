from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

MODEL_FEATURES = ["amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest", "newbalanceDest"]
MODEL_PATH = Path(__file__).parent / "week1_baseline_model.joblib"

app = FastAPI(title="FraudGuard Scoring API")
model = joblib.load(MODEL_PATH)


class Transaction(BaseModel):
    amount: float
    oldbalanceOrg: float
    newbalanceOrig: float
    oldbalanceDest: float
    newbalanceDest: float


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(transaction: Transaction):
    row = pd.DataFrame([{f: getattr(transaction, f) for f in MODEL_FEATURES}])
    probability = float(model.predict_proba(row)[0, 1])
    return {"isFraud": bool(probability >= 0.5), "fraud_probability": round(probability, 4)}
