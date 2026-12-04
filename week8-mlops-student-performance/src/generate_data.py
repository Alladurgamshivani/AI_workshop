from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def generate_dataset(n_samples=600, seed=42):
    rng = np.random.default_rng(seed)
    study = rng.uniform(0, 10, n_samples)
    attendance = rng.uniform(45, 100, n_samples)
    previous = rng.uniform(25, 100, n_samples)
    assignments = rng.integers(0, 11, n_samples)
    noise = rng.normal(0, 5, n_samples)
    score = np.clip(2.2*study + .22*attendance + .35*previous + 1.1*assignments + noise, 0, 100)
    out = ROOT / "data" / "student_performance.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({
        "study_hours": study.round(2),
        "attendance": attendance.round(2),
        "previous_score": previous.round(2),
        "assignments_completed": assignments,
        "final_score": score.round(2)
    }).to_csv(out, index=False)
    print(f"Generated {n_samples} rows: {out}")
    return out

if __name__ == "__main__":
    generate_dataset()
