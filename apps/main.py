import pickle
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel


MODEL_PATH = Path(__file__).resolve().parent / "models" / "rf_model.pkl"

with MODEL_PATH.open("rb") as file:
    model = pickle.load(file)

print(f"Model loaded from {MODEL_PATH}")

app = FastAPI()


class PredictionRequest(BaseModel):
    features: list[float]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(request: PredictionRequest):
    prediction = model.predict([request.features])
    return {"prediction": prediction[0].item()}