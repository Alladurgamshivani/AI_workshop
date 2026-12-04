from pathlib import Path
import joblib
import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
FEATURES = ["study_hours", "attendance", "previous_score", "assignments_completed"]
TARGET = "final_score"

def train_model():
    data_path = ROOT / "data" / "student_performance.csv"
    if not data_path.exists():
        from src.generate_data import generate_dataset
        generate_dataset()
    df = pd.read_csv(data_path)
    if df[FEATURES + [TARGET]].isnull().any().any():
        raise ValueError("Dataset has missing values; preprocess them before training.")

    X_train, X_test, y_train, y_test = train_test_split(
        df[FEATURES], df[TARGET], test_size=0.2, random_state=42
    )
    preprocessor = ColumnTransformer([("scale", StandardScaler(), FEATURES)])
    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(n_estimators=150, max_depth=8, random_state=42, n_jobs=-1))
    ])

    mlflow.set_tracking_uri(f"sqlite:///{ROOT / 'mlflow.db'}")
    mlflow.set_experiment("student-performance-prediction")
    with mlflow.start_run() as run:
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        metrics = {
            "mae": mean_absolute_error(y_test, pred),
            "rmse": mean_squared_error(y_test, pred) ** 0.5,
            "r2": r2_score(y_test, pred)
        }
        mlflow.log_params({"model_type": "RandomForestRegressor", "n_estimators": 150, "max_depth": 8})
        mlflow.log_metrics(metrics)
        mlflow.sklearn.log_model(
    model,
    name="student-performance-model",
    skops_trusted_types=["sklearn.tree._tree.Tree"]
)
        artifact_dir = ROOT / "artifacts"
        artifact_dir.mkdir(exist_ok=True)
        joblib.dump(model, artifact_dir / "model.joblib")
        print("MLflow run:", run.info.run_id)
        print("Metrics:", metrics)
        return model, metrics

if __name__ == "__main__":
    train_model()
