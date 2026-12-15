import pickle
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel


MODEL_PATH = Path(__file__).with_name("rf_model.pkl")

with MODEL_PATH.open("rb") as file:
    model = pickle.load(file)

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