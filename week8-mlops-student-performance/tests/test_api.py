import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_rejects_out_of_range_input():
    response = client.post("/predict", json={
        "study_hours": 30, "attendance": 90, "previous_score": 70, "assignments_completed": 8
    })
    assert response.status_code == 422

def test_prediction_after_training():
    from src.generate_data import generate_dataset
    from src.train import train_model
    generate_dataset(120)
    train_model()
    response = client.post("/predict", json={
        "study_hours": 4.5, "attendance": 90, "previous_score": 72, "assignments_completed": 8
    })
    assert response.status_code == 200
    assert 0 <= response.json()["predicted_final_score"] <= 100
