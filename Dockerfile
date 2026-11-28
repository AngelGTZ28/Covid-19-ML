FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app

WORKDIR /app

# Install curl for container health checks
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY app/ ./app/
COPY tests/ ./tests/
COPY models/ ./models/

# Copy cleaned Aguascalientes CSV if present during build
COPY COVID19MEXICO_CONSOLIDADO.csv* ./

# If cleaned CSV is present and model is not yet built, run training automatically
RUN if [ -f "COVID19MEXICO_CONSOLIDADO.csv" ] && [ ! -f "models/covid_ags_model.joblib" ]; then \
        python src/train_model.py; \
    fi

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD curl -f http://localhost:5000/health || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app.app:app"]
