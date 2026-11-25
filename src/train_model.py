import os
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
)

INPUT_CSV = os.getenv("CLEAN_CSV_PATH", "COVID19MEXICO_CONSOLIDADO.csv")
MODEL_DIR = os.getenv("MODEL_DIR", "models")
MODEL_PATH = os.path.join(MODEL_DIR, "covid_ags_model.joblib")
METRICS_PATH = os.path.join(MODEL_DIR, "metrics.json")

COMORBIDITY_COLS = [
    "DIABETES",
    "HIPERTENSION",
    "OBESIDAD",
    "EPOC",
    "ASMA",
    "INMUSUPR",
    "CARDIOVASCULAR",
    "RENAL_CRONICA",
    "TABAQUISMO",
]

FEATURE_COLS = ["EDAD", "SEXO_HOMBRE"] + COMORBIDITY_COLS

FEATURE_LABELS = {
    "EDAD": "Age (Years)",
    "SEXO_HOMBRE": "Male Sex",
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESIDAD": "Obesity",
    "EPOC": "COPD (EPOC)",
    "ASMA": "Asthma",
    "INMUSUPR": "Immunosuppression",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CRONICA": "Chronic Kidney Disease",
    "TABAQUISMO": "Smoking",
}


def train_and_evaluate():
    if not os.path.exists(INPUT_CSV):
        raise FileNotFoundError(
            f"Cleaned dataset '{INPUT_CSV}' not found. Run 'python src/cleaning.py' first."
        )

    os.makedirs(MODEL_DIR, exist_ok=True)
    print(f"Loading cleaned Aguascalientes dataset from '{INPUT_CSV}'...")

    df = pd.read_csv(INPUT_CSV, dtype={"ENTIDAD_UM": str}, low_memory=False)
    df = df[df["ENTIDAD_UM"] == "01"].copy()

    total_records = int(len(df))
    positive_cases = int((df["ESTATUS"] == "Positivo").sum())
    negative_cases = int((df["ESTATUS"] == "Negativo").sum())

    # Filter confirmed positive COVID-19 cases for clinical hospitalization triage modeling
    df_pos = df[df["ESTATUS"] == "Positivo"].copy()

    # Keep records with valid patient type (1=Outpatient, 2=Hospitalized), sex (1=F, 2=M), and age
    df_pos = df_pos[
        df_pos["TIPO_PACIENTE"].isin([1, 2])
        & df_pos["SEXO"].isin([1, 2])
        & df_pos["EDAD"].between(0, 115)
    ].copy()

    # Keep rows where comorbidities have valid binary codes (1=Yes, 2=No)
    for col in COMORBIDITY_COLS:
        if col in df_pos.columns:
            df_pos = df_pos[df_pos[col].isin([1, 2])]
            df_pos[col] = (df_pos[col] == 1).astype(int)
        else:
            df_pos[col] = 0

    df_pos["SEXO_HOMBRE"] = (df_pos["SEXO"] == 2).astype(int)
    df_pos["HOSPITALIZADO"] = (df_pos["TIPO_PACIENTE"] == 2).astype(int)

    if len(df_pos) < 20:
        raise ValueError("Insufficient valid positive records in Aguascalientes to train the classifier.")

    X = df_pos[FEATURE_COLS]
    y = df_pos["HOSPITALIZADO"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    pipeline = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            (
                "classifier",
                LogisticRegression(
                    max_iter=1000,
                    class_weight="balanced",
                    random_state=42,
                ),
            ),
        ]
    )

    print("Training Scikit-Learn Logistic Regression Classifier...")
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    y_prob = pipeline.predict_proba(X_test)[:, 1]

    tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()

    # Extract standardized feature weights from Logistic Regression
    coefficients = pipeline.named_steps["classifier"].coef_[0]
    feature_importance = sorted(
        [
            {
                "feature": feat,
                "label": FEATURE_LABELS.get(feat, feat),
                "weight": round(float(coef), 4),
            }
            for feat, coef in zip(FEATURE_COLS, coefficients)
        ],
        key=lambda item: abs(item["weight"]),
        reverse=True,
    )

    metrics_payload = {
        "entity": "01 - Aguascalientes, Mexico",
        "model_algorithm": "Scikit-Learn Logistic Regression (Balanced)",
        "prediction_target": "Hospitalization Risk (Confirmed COVID-19 Cases)",
        "dataset_stats": {
            "total_aguascalientes_records": total_records,
            "positive_cases": positive_cases,
            "negative_cases": negative_cases,
            "valid_ml_samples": int(len(df_pos)),
            "training_samples": int(len(X_train)),
            "test_samples": int(len(X_test)),
            "hospitalization_rate_percent": round(float(y.mean() * 100), 2),
        },
        "metrics": {
            "accuracy": round(float(accuracy_score(y_test, y_pred) * 100), 2),
            "precision": round(float(precision_score(y_test, y_pred, zero_division=0) * 100), 2),
            "recall": round(float(recall_score(y_test, y_pred, zero_division=0) * 100), 2),
            "f1_score": round(float(f1_score(y_test, y_pred, zero_division=0) * 100), 2),
            "roc_auc": round(float(roc_auc_score(y_test, y_prob) * 100), 2),
        },
        "confusion_matrix": {
            "true_negatives": int(tn),
            "false_positives": int(fp),
            "false_negatives": int(fn),
            "true_positives": int(tp),
        },
        "feature_importance": feature_importance,
        "feature_columns": FEATURE_COLS,
    }

    joblib.dump(pipeline, MODEL_PATH)
    with open(METRICS_PATH, "w", encoding="utf-8") as f:
        json.dump(metrics_payload, f, indent=2)

    print(f"Model saved to: {MODEL_PATH}")
    print(f"Metrics saved to: {METRICS_PATH}")
    print(f"Test Accuracy: {metrics_payload['metrics']['accuracy']}% | ROC-AUC: {metrics_payload['metrics']['roc_auc']}%")
    return metrics_payload


if __name__ == "__main__":
    train_and_evaluate()