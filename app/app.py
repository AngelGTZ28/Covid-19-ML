import os
import json
import joblib
import pandas as pd
from flask import Flask, render_template, request, jsonify

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.getenv("MODEL_PATH", os.path.join(BASE_DIR, "models", "covid_ags_model.joblib"))
METRICS_PATH = os.getenv("METRICS_PATH", os.path.join(BASE_DIR, "models", "metrics.json"))

app = Flask(__name__, template_folder="templates")

FEATURE_COLS = [
    "EDAD",
    "SEXO_HOMBRE",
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


def load_artifacts():
    if not os.path.exists(MODEL_PATH) or not os.path.exists(METRICS_PATH):
        raise FileNotFoundError(
            "Model artifacts not found. Run 'python src/train_model.py' before starting the web app."
        )
    model = joblib.load(MODEL_PATH)
    with open(METRICS_PATH, "r", encoding="utf-8") as f:
        metrics = json.load(f)
    return model, metrics


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "entity": "01-Aguascalientes"}), 200


@app.route("/", methods=["GET"])
def index():
    _, metrics = load_artifacts()
    return render_template("index.html", data=metrics)


@app.route("/api/metrics", methods=["GET"])
def api_metrics():
    _, metrics = load_artifacts()
    return jsonify(metrics), 200


@app.route("/api/predict", methods=["POST"])
def predict():
    model, _ = load_artifacts()
    payload = request.get_json(force=True)

    try:
        age = float(payload.get("EDAD", 35))
        if age < 0 or age > 115:
            return jsonify({"error": "Age must be between 0 and 115."}), 400

        row = {
            "EDAD": age,
            "SEXO_HOMBRE": int(payload.get("SEXO_HOMBRE", 0)),
            "DIABETES": int(payload.get("DIABETES", 0)),
            "HIPERTENSION": int(payload.get("HIPERTENSION", 0)),
            "OBESIDAD": int(payload.get("OBESIDAD", 0)),
            "EPOC": int(payload.get("EPOC", 0)),
            "ASMA": int(payload.get("ASMA", 0)),
            "INMUSUPR": int(payload.get("INMUSUPR", 0)),
            "CARDIOVASCULAR": int(payload.get("CARDIOVASCULAR", 0)),
            "RENAL_CRONICA": int(payload.get("RENAL_CRONICA", 0)),
            "TABAQUISMO": int(payload.get("TABAQUISMO", 0)),
        }

        input_df = pd.DataFrame([row])[FEATURE_COLS]
        prob_hospitalized = float(model.predict_proba(input_df)[0][1])
        pred_class = int(model.predict(input_df)[0])

        return jsonify(
            {
                "prediction": pred_class,
                "risk_level": "High Hospitalization Risk" if pred_class == 1 else "Low Hospitalization Risk (Outpatient)",
                "probability_percent": round(prob_hospitalized * 100, 2),
            }
        ), 200

    except (ValueError, TypeError) as exc:
        return jsonify({"error": f"Invalid input payload: {str(exc)}"}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)