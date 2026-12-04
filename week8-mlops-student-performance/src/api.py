from pathlib import Path
from functools import lru_cache
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "artifacts" / "model.joblib"
app = FastAPI(title="Student Performance Prediction API", version="1.0.0")

class StudentFeatures(BaseModel):
    study_hours: float = Field(ge=0, le=24)
    attendance: float = Field(ge=0, le=100)
    previous_score: float = Field(ge=0, le=100)
    assignments_completed: int = Field(ge=0, le=100)

@lru_cache(maxsize=1)
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("Model missing. Run `python -m src.train` first.")
    return joblib.load(MODEL_PATH)

@app.get("/health")
def health():
    return {"status": "ok", "model_available": MODEL_PATH.exists()}

@app.get("/model-info")
def model_info():
    return {"model_file": MODEL_PATH.name, "model_available": MODEL_PATH.exists()}

@app.post("/predict")
def predict(features: StudentFeatures):
    try:
        model = load_model()
        prediction = float(model.predict(pd.DataFrame([features.model_dump()]))[0])
        return {"predicted_final_score": round(max(0.0, min(100.0, prediction)), 2)}
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Prediction failed.") from exc
