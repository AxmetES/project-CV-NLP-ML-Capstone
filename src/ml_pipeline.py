# src/ml_pipeline.py
import re
import joblib
import numpy as np
from pathlib import Path

from config import settings

# Топ навыки (те же что при обучении)
TOP_SKILLS = [
    "python", "java", "javascript", "sql", "linux",
    "docker", "git", "php", "mysql", "postgresql",
    "react", "django", "1с", "windows server", "active directory"
]

model = joblib.load(settings.MODEL_PATH)
feature_cols = joblib.load(settings.FEATURES_PATH)

def predict_salary(skills: list, experience_years: float = 0.0) -> int:
    """Предсказывает зарплату по навыкам и опыту"""
    features = {
        "experience_years": experience_years,
        "skills_count": len(skills),
    }
    for skill in TOP_SKILLS:
        features[f"skill_{skill}"] = 1 if skill in skills else 0

    import pandas as pd
    X = pd.DataFrame([features])[feature_cols]
    salary = model.predict(X)[0]
    return int(salary)


if __name__ == "__main__":
    skills = ["python", "django", "sql", "git", "linux"]
    salary = predict_salary(skills, experience_years=3.0)
    print(f"Предсказанная зарплата: {salary:,} руб.")