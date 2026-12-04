# Week 8 – Student Performance Prediction: End-to-End MLOps

Starter project using Scikit-learn, MLflow, FastAPI, Docker, Pytest and GitHub Actions.

**Data note:** This starter generates synthetic data so the pipeline runs immediately. Synthetic-data metrics are only for demonstrating the workflow. Replace it with a suitable public/approved dataset before making real-world claims.

## Quick start (Python 3.10+)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.generate_data
python -m src.train
uvicorn src.api:app --reload
```

Open http://127.0.0.1:8000/docs.

Example:
```bash
curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d '{"study_hours":4.5,"attendance":90,"previous_score":72,"assignments_completed":8}'
```

## MLflow
Training logs parameters, metrics and the model to local `mlruns/`.
```bash
mlflow ui --backend-store-uri ./mlruns
```
Open http://127.0.0.1:5000. The script also saves `artifacts/model.joblib` for API inference. The local file store is a workshop demo, not a shared production registry.

## Docker
```bash
docker build -t student-performance-api .
docker run --rm -p 8000:8000 student-performance-api
```

## Tests
```bash
pytest -q
```

## Project layout
- `src/`: data generation, training and API
- `tests/`: API tests
- `docs/`: AI security and system design notes
- `.github/workflows/ci.yml`: automated test workflow

## Before production
Add authentication/authorization, HTTPS, rate limiting, secret management, centralized monitoring, artifact access controls and a proper remote MLflow tracking/registry backend. Do not use this demonstration model to grade, rank or make high-impact decisions about real students.
