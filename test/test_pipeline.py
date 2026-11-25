import os
import pandas as pd
import pytest

import src.cleaning as cleaning
import src.train_model as train_model
from app.app import app


def _create_sample_raw_csv(file_path):
    """Generates a realistic sample of Mexican federal COVID-19 records across multiple states."""
    rows = []
    for i in range(60):
        # Mix Aguascalientes ("01") with Mexico City ("09") and Jalisco ("14")
        entidad = "01" if i < 45 else ("09" if i < 53 else "14")
        clasificacion = 1 if i % 2 == 0 else 7  # 1 -> Positivo, 7 -> Negativo
        tipo_paciente = 2 if (i % 4 == 0) else 1  # 2 -> Hospitalizado, 1 -> Ambulatorio
        rows.append(
            {
                "FECHA_ACTUALIZACION": "2024-05-01",
                "ID_REGISTRO": f"REG{i:04d}",
                "ENTIDAD_UM": entidad,
                "SEXO": 2 if i % 2 == 0 else 1,
                "ENTIDAD_NAC": entidad,
                "ENTIDAD_RES": entidad,
                "MUNICIPIO_RES": "001",
                "TIPO_PACIENTE": tipo_paciente,
                "NEUMONIA": 2,
                "EDAD": 25 + (i % 55),
                "EMBARAZO": 97,
                "INDIGENA": 2,
                "DIABETES": 1 if i % 5 == 0 else 2,
                "EPOC": 2,
                "ASMA": 2,
                "INMUSUPR": 2,
                "HIPERTENSION": 1 if i % 4 == 0 else 2,
                "CARDIOVASCULAR": 2,
                "OBESIDAD": 1 if i % 3 == 0 else 2,
                "RENAL_CRONICA": 2,
                "TABAQUISMO": 2,
                "CLASIFICACION_FINAL": clasificacion,
                "PAIS_ORIGEN": "97",
                "PAIS_NACIONALIDAD": "Mexico",
                "MIGRANTE": 99,
                "OTRA_COM": 2,
                "HABLA_LENGUA_INDIG": 2,
            }
        )
    pd.DataFrame(rows).to_csv(file_path, index=False)


def test_end_to_end_pipeline(tmp_path, monkeypatch):
    raw_dir = tmp_path / "csv"
    raw_dir.mkdir()
    raw_csv = raw_dir / "COVID_2023_SAMPLE.csv"
    clean_csv = tmp_path / "COVID19MEXICO_CONSOLIDADO.csv"
    model_dir = tmp_path / "models"

    _create_sample_raw_csv(raw_csv)

    # 1. Test cleaning.py filtering strictly for Aguascalientes ("01")
    monkeypatch.setattr(cleaning, "CARPETA_CSV", str(raw_dir))
    monkeypatch.setattr(cleaning, "ARCHIVO_SALIDA", str(clean_csv))
    monkeypatch.setattr(cleaning, "ENTIDAD_FILTRO", "01")

    cleaning.procesar_csvs()
    assert clean_csv.exists()

    df_clean = pd.read_csv(clean_csv, dtype={"ENTIDAD_UM": str})
    assert len(df_clean) == 45
    assert set(df_clean["ENTIDAD_UM"].unique()) == {"01"}
    assert "ESTATUS" in df_clean.columns
    assert "ID_REGISTRO" not in df_clean.columns

    # 2. Test Scikit-Learn model training
    monkeypatch.setattr(train_model, "INPUT_CSV", str(clean_csv))
    monkeypatch.setattr(train_model, "MODEL_DIR", str(model_dir))
    monkeypatch.setattr(train_model, "MODEL_PATH", str(model_dir / "covid_ags_model.joblib"))
    monkeypatch.setattr(train_model, "METRICS_PATH", str(model_dir / "metrics.json"))

    metrics = train_model.train_and_evaluate()
    assert "accuracy" in metrics["metrics"]
    assert 0 <= metrics["metrics"]["accuracy"] <= 100

    # 3. Test Flask endpoints
    import app.app as flask_module

    monkeypatch.setattr(flask_module, "MODEL_PATH", str(model_dir / "covid_ags_model.joblib"))
    monkeypatch.setattr(flask_module, "METRICS_PATH", str(model_dir / "metrics.json"))

    client = app.test_client()
    health_res = client.get("/health")
    assert health_res.status_code == 200

    home_res = client.get("/")
    assert home_res.status_code == 200
    assert b"Aguascalientes" in home_res.data

    pred_res = client.post(
        "/api/predict",
        json={"EDAD": 68, "SEXO_HOMBRE": 1, "DIABETES": 1, "HIPERTENSION": 1},
    )
    assert pred_res.status_code == 200
    pred_json = pred_res.get_json()
    assert "probability_percent" in pred_json