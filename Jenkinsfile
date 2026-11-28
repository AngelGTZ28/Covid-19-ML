pipeline {
    agent any

    environment {
        IMAGE_NAME = "covid-19-ml"
        CONTAINER_NAME = "covid-19-ml-prod"
        APP_PORT = "5000"
    }

    stages {
        stage('1. Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('2. Python Environment & Automated Tests') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                    pytest -v
                '''
            }
        }

        stage('3. Train Model (If Dataset Present)') {
            steps {
                sh '''
                    . venv/bin/activate
                    if [ -f "COVID19MEXICO_CONSOLIDADO.csv" ]; then
                        python src/train_model.py
                    else
                        echo "Consolidated CSV not found in workspace; using committed model artifacts or generating test model."
                        python -c "
import tempfile, pathlib, src.cleaning as c, src.train_model as t
from tests.test_pipeline import _create_sample_raw_csv
tmp = pathlib.Path(tempfile.mkdtemp())
raw = tmp / 'sample.csv'
_create_sample_raw_csv(raw)
c.CARPETA_CSV = str(tmp)
c.ARCHIVO_SALIDA = 'COVID19MEXICO_CONSOLIDADO.csv'
c.procesar_csvs()
t.train_and_evaluate()
"
                    fi
                '''
            }
        }

        stage('4. Build Docker Image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest .'
            }
        }

        stage('5. Deploy & Smoke Test Container') {
            steps {
                sh '''
                    docker stop ${CONTAINER_NAME} || true
                    docker rm ${CONTAINER_NAME} || true
                    docker run -d --name ${CONTAINER_NAME} -p ${APP_PORT}:5000 --restart unless-stopped ${IMAGE_NAME}:latest
                    sleep 5
                    curl -f http://localhost:${APP_PORT}/health
                '''
            }
        }
    }

    post {
        always {
            sh 'rm -rf venv'
        }
        success {
            echo "Pipeline succeeded! Application is live at http://localhost:${APP_PORT}"
        }
        failure {
            echo "Pipeline failed! Check stage logs above."
        }
    }
}
