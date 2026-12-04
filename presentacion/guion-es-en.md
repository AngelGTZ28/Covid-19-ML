# COVID-19-ML · Guion bilingüe / Bilingual script

Narración completa del video explicativo, escena por escena, en español e inglés.

> ¿Dos presentadores? Usa el guion combinado `guion-dos-speakers.md` o los guiones individuales `guion-speaker-a.md` y `guion-speaker-b.md`.
>
> Two presenters? Use the combined `guion-dos-speakers.md` or the individual cue sheets `guion-speaker-a.md` and `guion-speaker-b.md`.

| Dato / Item | Español | English |
| --- | --- | --- |
| Proyecto / Project | COVID-19-ML (Aguascalientes, México) | COVID-19-ML (Aguascalientes, Mexico) |
| Video interactivo / Interactive video | `presentacion/index.html` | `presentacion/en/index.html` |
| Duración / Duration | 6:29 | 6:23 |
| Voz / Voice | `es-MX-DaliaNeural` | `en-US-AriaNeural` |
| Escenas / Scenes | 10 | 10 |
| Segmentos / Segments | 48 | 48 |

> El audio está incrustado en cada HTML: no requiere internet ni voces del sistema.
> Audio is embedded in each HTML file: no internet or system voices required.

## Mapa de escenas / Scene map

| # | Español | English | ES | EN |
| --- | --- | --- | --- | --- |
| 01 | Introducción | Introduction | 0:34 | 0:31 |
| 02 | El problema y los datos | The problem and the data | 0:41 | 0:42 |
| 03 | ETL: consolidar sin agotar la memoria | ETL: consolidate without exhausting memory | 0:40 | 0:39 |
| 04 | Del registro clínico a la etiqueta | From clinical record to label | 0:42 | 0:41 |
| 05 | El modelo y sus métricas | The model and its metrics | 0:45 | 0:43 |
| 06 | Qué pesa en la decisión | What drives the decision | 0:33 | 0:32 |
| 07 | La API y el dashboard | The API and the dashboard | 0:40 | 0:41 |
| 08 | Docker: un artefacto reproducible | Docker: a reproducible artifact | 0:38 | 0:38 |
| 09 | CI/CD: cada push validado | CI/CD: every push validated | 0:34 | 0:35 |
| 10 | Cierre y cómo ejecutarlo | Wrap-up and how to run it | 0:42 | 0:40 |

---

## 01 · Introducción / Introduction

**Duración / Duration:** ES 0:34 · EN 0:31

### Español

Este es COVID-19 ML: un proyecto de extremo a extremo que convierte seis años de datos abiertos de COVID-19 en México en una predicción de riesgo de hospitalización.

El recorrido completo: extracción y limpieza de datos, entrenamiento de un modelo, una API con dashboard web, empaquetado con Docker y automatización con CI/CD.

Todo enfocado en una sola entidad: Aguascalientes, clave cero uno.

Acompáñanos a ver cómo cada pieza encaja, con las cifras reales del proyecto.

### English

This is COVID-19 ML: an end-to-end project that turns six years of open COVID-19 data from Mexico into a hospitalization risk prediction.

The full journey: data extraction and cleaning, model training, an API with a web dashboard, Docker packaging and CI/CD automation.

Everything focuses on a single state: Aguascalientes, key zero one.

Join us to see how every piece fits together, using the project's real numbers.

---

## 02 · El problema y los datos / The problem and the data

**Duración / Duration:** ES 0:41 · EN 0:42

### Español

El punto de partida son los archivos CSV publicados por la Secretaría de Salud: un archivo por año, de dos mil veinte a dos mil veinticinco.

En total, cerca de tres gigabytes de registros clínicos y sociodemográficos.

En lugar de cargar todo el país, el pipeline filtra la entidad de estudio: Aguascalientes, con la clave cero uno.

Tras el filtro quedan doscientos setenta y un mil setenta y cinco registros; de ellos, ciento once mil doscientos setenta y uno son casos positivos.

Después de validar edad, sexo, tipo de paciente y comorbilidades, quedan ciento diez mil cuatrocientos treinta y tres muestras útiles para machine learning.

### English

The starting point is the CSV files published by the Ministry of Health: one file per year, from twenty twenty to twenty twenty-five.

That is about three gigabytes of clinical and sociodemographic records in total.

Instead of loading the whole country, the pipeline filters the state under study: Aguascalientes, key zero one.

After filtering, two hundred seventy-one thousand and seventy-five records remain; of these, one hundred eleven thousand two hundred seventy-one are positive cases.

After validating age, sex, patient type and comorbidities, one hundred ten thousand four hundred thirty-three samples are left for machine learning.

---

## 03 · ETL: consolidar sin agotar la memoria / ETL: consolidate without exhausting memory

**Duración / Duration:** ES 0:40 · EN 0:39

### Español

La primera etapa es el ETL, implementado en el archivo cleaning punto py.

El script descubre recursivamente todos los CSV y los ordena por año. Luego los lee por bloques de doscientas mil filas para no agotar la memoria RAM.

Cada bloque se filtra por entidad, se le quitan columnas que no aportan y se homologan los nombres que cambiaron a partir de dos mil veinticuatro.

La clasificación final se reduce de siete variantes a dos estatus: positivo o negativo, usando un mapeo explícito.

Los bloques se concatenan en modo append en un único archivo consolidado, manteniendo siempre el mismo orden de columnas.

### English

The first stage is the ETL, implemented in the cleaning dot py file.

The script recursively discovers every CSV and sorts them by year. It then reads them in blocks of two hundred thousand rows so memory is never exhausted.

Each block is filtered by state, unused columns are dropped, and column names that changed from twenty twenty-four onward are standardized.

The final classification is reduced from seven variants to two statuses: positive or negative, using an explicit mapping.

The blocks are appended to a single consolidated file, always keeping the same column order.

---

## 04 · Del registro clínico a la etiqueta / From clinical record to label

**Duración / Duration:** ES 0:42 · EN 0:41

### Español

Para el modelo no usamos todos los registros, sino solo los casos confirmados de COVID-19.

La variable objetivo es la hospitalización: uno si el paciente fue hospitalizado y cero si fue ambulatorio.

Como predictores usamos once variables clínicas: edad, sexo y nueve comorbilidades, como diabetes, hipertensión, obesidad, enfermedad renal crónica o tabaquismo.

La tasa de hospitalización es de nueve punto uno por ciento, así que hay un fuerte desbalance de clases; por eso el modelo usa pesos balanceados.

También se valida que las edades estén entre cero y ciento quince años y que las comorbilidades tengan códigos binarios válidos.

### English

For the model we do not use every record, only confirmed COVID-19 cases.

The target variable is hospitalization: one if the patient was hospitalized and zero if outpatient.

As predictors we use eleven clinical variables: age, sex and nine comorbidities such as diabetes, hypertension, obesity, chronic kidney disease and smoking.

The hospitalization rate is nine point one percent, so the classes are strongly imbalanced; that is why the model uses balanced class weights.

The pipeline also checks that ages are between zero and one hundred fifteen and that comorbidities have valid binary codes.

---

## 05 · El modelo y sus métricas / The model and its metrics

**Duración / Duration:** ES 0:45 · EN 0:43

### Español

El entrenamiento está en train_model punto py. Dividimos los datos en ochenta por ciento para entrenar y veinte por ciento para probar, de forma estratificada.

El modelo es una regresión logística precedida por un escalador estándar, dentro de un pipeline de Scikit-Learn.

Elegimos regresión logística por su interpretabilidad, su rapidez y su buen desempeño en datos tabulares clínicos.

En el conjunto de prueba obtiene ochenta y cuatro punto cinco seis por ciento de exactitud, setenta y tres punto veintitrés por ciento de recall y un ROC-AUC de ochenta y cuatro punto setenta y nueve.

El recall alto es clave en tamizaje: detecta casi tres de cada cuatro hospitalizaciones reales, a costa de una precisión menor.

### English

Training lives in train model dot py. We split the data into eighty percent for training and twenty percent for testing, in a stratified way.

The model is a logistic regression preceded by a standard scaler, inside a Scikit-Learn pipeline.

We chose logistic regression for its interpretability, its speed and its strong performance on tabular clinical data.

On the test set it reaches eighty-four point five six percent accuracy, seventy-three point two three percent recall and a ROC-AUC of eighty-four point seven nine.

High recall matters in screening: it catches almost three out of four actual hospitalizations, at the cost of lower precision.

---

## 06 · Qué pesa en la decisión / What drives the decision

**Duración / Duration:** ES 0:33 · EN 0:32

### Español

Al ser un modelo lineal, podemos leer sus coeficientes estandarizados como el peso de cada variable.

La edad es, por mucho, el factor más importante, con un peso de cero punto setenta y cuatro.

Le siguen diabetes, enfermedad renal crónica, hipertensión y sexo masculino; después inmunosupresión, enfermedad cardiovascular, EPOC, obesidad, asma y tabaquismo.

Estos pesos describen asociación dentro del modelo, no causalidad; son una herramienta de apoyo, no un diagnóstico.

### English

Because it is a linear model, we can read its standardized coefficients as the weight of each variable.

Age is by far the most important factor, with a weight of zero point seventy-four.

It is followed by diabetes, chronic kidney disease, hypertension and male sex; then immunosuppression, cardiovascular disease, COPD, obesity, asthma and smoking.

These weights describe association within the model, not causation; they are a support tool, not a diagnosis.

---

## 07 · La API y el dashboard / The API and the dashboard

**Duración / Duration:** ES 0:40 · EN 0:41

### Español

El modelo entrenado se guarda con joblib, junto con un archivo metrics punto json.

La aplicación Flask carga ambos artefactos y expone cuatro rutas: health para el chequeo de salud, la página principal con el dashboard, metrics con las métricas y predict para la inferencia.

El dashboard muestra los indicadores del dataset, la matriz de confusión, los pesos de las variables y un simulador interactivo.

El simulador envía edad, sexo y comorbilidades; la API valida los datos y devuelve la probabilidad de hospitalización y el nivel de riesgo.

En producción, Gunicorn sirve la aplicación con dos workers en el puerto cinco mil.

### English

The trained model is saved with joblib, together with a metrics dot json file.

The Flask application loads both artifacts and exposes four routes: health for the health check, the main page with the dashboard, metrics for the metrics, and predict for inference.

The dashboard shows the dataset indicators, the confusion matrix, the variable weights and an interactive simulator.

The simulator sends age, sex and comorbidities; the API validates the data and returns the hospitalization probability and the risk level.

In production, Gunicorn serves the application with two workers on port five thousand.

---

## 08 · Docker: un artefacto reproducible / Docker: a reproducible artifact

**Duración / Duration:** ES 0:38 · EN 0:38

### Español

Docker garantiza que todo funcione igual en cualquier máquina.

La imagen parte de Python tres punto once slim, instala las dependencias y copia el código, los tests y los modelos.

Si el CSV consolidado está presente y el modelo aún no existe, el build entrena automáticamente durante la construcción de la imagen.

El contenedor expone el puerto cinco mil, ejecuta Gunicorn y declara un health check que consulta la ruta health cada treinta segundos.

Con Docker Compose se publica el puerto, se montan los volúmenes de modelos y CSV, se define la entidad cero uno y se reinicia el servicio si falla.

### English

Docker makes everything work the same on any machine.

The image starts from Python three point eleven slim, installs the dependencies and copies the code, the tests and the models.

If the consolidated CSV is present and the model does not exist yet, the build trains automatically while the image is being built.

The container exposes port five thousand, runs Gunicorn and declares a health check that calls the health route every thirty seconds.

Docker Compose publishes the port, mounts the model and CSV volumes, sets the state to zero one and restarts the service if it fails.

---

## 09 · CI/CD: cada push validado / CI/CD: every push validated

**Duración / Duration:** ES 0:34 · EN 0:35

### Español

La integración y entrega continua están definidas para dos plataformas: GitHub Actions y Jenkins.

En cada push a main, el pipeline instala dependencias, ejecuta la suite de Pytest y genera artefactos de modelo con datos de prueba.

Después construye la imagen Docker y levanta un contenedor temporal para probar la ruta health.

En Jenkins, además se detiene el contenedor anterior, se despliega el nuevo y se valida con un smoke test.

Si cualquier etapa falla, el pipeline se detiene: solo llega a producción lo que pasa pruebas.

### English

Continuous integration and delivery are defined for two platforms: GitHub Actions and Jenkins.

On every push to main, the pipeline installs dependencies, runs the Pytest suite and generates model artifacts from sample data.

It then builds the Docker image and starts a temporary container to test the health route.

In Jenkins, it also stops the previous container, deploys the new one and validates it with a smoke test.

If any stage fails, the pipeline stops: only what passes the tests reaches production.

---

## 10 · Cierre y cómo ejecutarlo / Wrap-up and how to run it

**Duración / Duration:** ES 0:42 · EN 0:40

### Español

Así queda el flujo completo: CSV crudos, ETL por bloques, dataset consolidado, entrenamiento, artefactos, API y dashboard, contenedor y CI/CD.

Para ejecutarlo localmente basta con levantar los servicios con Docker Compose y abrir localhost cinco mil.

El repositorio incluye pruebas de extremo a extremo que validan limpieza, entrenamiento y endpoints.

Este proyecto es una demostración académica de ingeniería de machine learning; no sustituye el juicio de un profesional de la salud.

COVID-19 ML: de datos crudos a una decisión informada, con calidad y automatización en cada etapa.

### English

So this is the complete flow: raw CSVs, chunked ETL, consolidated dataset, training, artifacts, API and dashboard, container and CI/CD.

To run it locally, just start the services with Docker Compose and open localhost five thousand.

The repository includes end-to-end tests that validate cleaning, training and the endpoints.

This project is an academic machine-learning engineering demo; it does not replace the judgment of a healthcare professional.

COVID-19 ML: from raw data to an informed decision, with quality and automation at every stage.

---

## Notas de producción / Production notes

- Español: 10 escenas, 48 segmentos, audio `es-MX-DaliaNeural` incrustado en `presentacion/index.html`.
- English: 10 scenes, 48 segments, `en-US-AriaNeural` audio embedded in `presentacion/en/index.html`.
- Los subtítulos se sincronizan con cada segmento; el botón de silencio usa un temporizador interno.
- Subtitles are synced to each segment; the mute button falls back to an internal timer.
- Para regenerar el audio hace falta conexión y `edge-tts`; el HTML final funciona sin conexión.
- Regenerating the audio requires a connection and `edge-tts`; the final HTML works offline.
