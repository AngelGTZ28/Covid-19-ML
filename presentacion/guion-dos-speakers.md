# COVID-19-ML · Guion para dos speakers

**Two-speaker bilingual script** · Aguascalientes · 10 escenas / 10 scenes

Guion completo del video explicativo repartido entre dos voces. Incluye la versión en español y en inglés de cada intervención, con tiempos aproximados tomados de la narración original.

The full explainer script split between two voices, with the Spanish and English version of every line and approximate timings taken from the original narration.

## Reparto / Casting

| | Speaker A | Speaker B |
| --- | --- | --- |
| Rol / Role | Abre el video, presenta el contexto y cierra con la idea final. | Entra en los detalles técnicos, las cifras y las herramientas. |
| Segmentos / Segments | 24 | 24 |
| Español | 3:21 | 3:08 |
| English | 3:18 | 3:05 |

**Convención / Convention**

- Los turnos alternan por bloque narrativo; no se parte una idea a la mitad.
- Los tiempos indican el inicio y el fin de cada intervención **dentro de su escena**, no del video completo.
- Speaker A dice la primera frase del video y la última.
- Deja una pausa breve de 0.3–0.5 s al cambiar de voz.

**Voces sugeridas / Suggested voices**

| Idioma | Speaker A | Speaker B |
| --- | --- | --- |
| Español | `es-MX-DaliaNeural` | `es-MX-JorgeNeural` |
| English | `en-US-AriaNeural` | `en-US-GuyNeural` |

> Los videos actuales (`index.html` y `en/index.html`) conservan una sola voz. Este documento es el guion para grabar una versión de dos voces o para presentar en vivo.

## Mapa de escenas / Scene map

| # | Escena / Scene | ES | EN | A | B |
| --- | --- | --- | --- | --- | --- |
| 01 | Introducción / Introduction | 0:34 | 0:31 | 2 | 2 |
| 02 | El problema y los datos / The problem and the data | 0:41 | 0:42 | 3 | 2 |
| 03 | ETL: consolidar sin agotar la memoria / ETL: consolidate without exhausting memory | 0:40 | 0:39 | 2 | 3 |
| 04 | Del registro clínico a la etiqueta / From clinical record to label | 0:42 | 0:41 | 3 | 2 |
| 05 | El modelo y sus métricas / The model and its metrics | 0:45 | 0:43 | 2 | 3 |
| 06 | Qué pesa en la decisión / What drives the decision | 0:33 | 0:32 | 2 | 2 |
| 07 | La API y el dashboard / The API and the dashboard | 0:40 | 0:41 | 3 | 2 |
| 08 | Docker: un artefacto reproducible / Docker: a reproducible artifact | 0:38 | 0:38 | 2 | 3 |
| 09 | CI/CD: cada push validado / CI/CD: every push validated | 0:34 | 0:35 | 2 | 3 |
| 10 | Cierre y cómo ejecutarlo / Wrap-up and how to run it | 0:42 | 0:40 | 3 | 2 |
| | **Total** | **6:29** | **6:23** | **24** | **24** |

---

## 01 · Introducción / Introduction

**Duración / Duration:** ES 0:34 · EN 0:31 · **Turnos / Turns:** A 2 · B 2

**A · 1** · ES 0:00–0:11 · EN 0:00–0:10

> **ES** — Este es COVID-19 ML: un proyecto de extremo a extremo que convierte seis años de datos abiertos de COVID-19 en México en una predicción de riesgo de hospitalización.
>
> **EN** — This is COVID-19 ML: an end-to-end project that turns six years of open COVID-19 data from Mexico into a hospitalization risk prediction.

**B · 2** · ES 0:11–0:23 · EN 0:10–0:20

> **ES** — El recorrido completo: extracción y limpieza de datos, entrenamiento de un modelo, una API con dashboard web, empaquetado con Docker y automatización con CI/CD.
>
> **EN** — The full journey: data extraction and cleaning, model training, an API with a web dashboard, Docker packaging and CI/CD automation.

**A · 3** · ES 0:23–0:29 · EN 0:20–0:25

> **ES** — Todo enfocado en una sola entidad: Aguascalientes, clave cero uno.
>
> **EN** — Everything focuses on a single state: Aguascalientes, key zero one.

**B · 4** · ES 0:29–0:34 · EN 0:25–0:31

> **ES** — Acompáñanos a ver cómo cada pieza encaja, con las cifras reales del proyecto.
>
> **EN** — Join us to see how every piece fits together, using the project's real numbers.

---

## 02 · El problema y los datos / The problem and the data

**Duración / Duration:** ES 0:41 · EN 0:42 · **Turnos / Turns:** A 3 · B 2

**A · 1** · ES 0:00–0:09 · EN 0:00–0:09

> **ES** — El punto de partida son los archivos CSV publicados por la Secretaría de Salud: un archivo por año, de dos mil veinte a dos mil veinticinco.
>
> **EN** — The starting point is the CSV files published by the Ministry of Health: one file per year, from twenty twenty to twenty twenty-five.

**B · 2** · ES 0:09–0:15 · EN 0:09–0:14

> **ES** — En total, cerca de tres gigabytes de registros clínicos y sociodemográficos.
>
> **EN** — That is about three gigabytes of clinical and sociodemographic records in total.

**A · 3** · ES 0:15–0:23 · EN 0:14–0:22

> **ES** — En lugar de cargar todo el país, el pipeline filtra la entidad de estudio: Aguascalientes, con la clave cero uno.
>
> **EN** — Instead of loading the whole country, the pipeline filters the state under study: Aguascalientes, key zero one.

**B · 4** · ES 0:23–0:32 · EN 0:22–0:32

> **ES** — Tras el filtro quedan doscientos setenta y un mil setenta y cinco registros; de ellos, ciento once mil doscientos setenta y uno son casos positivos.
>
> **EN** — After filtering, two hundred seventy-one thousand and seventy-five records remain; of these, one hundred eleven thousand two hundred seventy-one are positive cases.

**A · 5** · ES 0:32–0:41 · EN 0:32–0:42

> **ES** — Después de validar edad, sexo, tipo de paciente y comorbilidades, quedan ciento diez mil cuatrocientos treinta y tres muestras útiles para machine learning.
>
> **EN** — After validating age, sex, patient type and comorbidities, one hundred ten thousand four hundred thirty-three samples are left for machine learning.

---

## 03 · ETL: consolidar sin agotar la memoria / ETL: consolidate without exhausting memory

**Duración / Duration:** ES 0:40 · EN 0:39 · **Turnos / Turns:** A 2 · B 3

**B · 1** · ES 0:00–0:06 · EN 0:00–0:05

> **ES** — La primera etapa es el ETL, implementado en el archivo cleaning punto py.
>
> **EN** — The first stage is the ETL, implemented in the cleaning dot py file.

**A · 2** · ES 0:06–0:16 · EN 0:05–0:16

> **ES** — El script descubre recursivamente todos los CSV y los ordena por año. Luego los lee por bloques de doscientas mil filas para no agotar la memoria RAM.
>
> **EN** — The script recursively discovers every CSV and sorts them by year. It then reads them in blocks of two hundred thousand rows so memory is never exhausted.

**B · 3** · ES 0:16–0:24 · EN 0:16–0:25

> **ES** — Cada bloque se filtra por entidad, se le quitan columnas que no aportan y se homologan los nombres que cambiaron a partir de dos mil veinticuatro.
>
> **EN** — Each block is filtered by state, unused columns are dropped, and column names that changed from twenty twenty-four onward are standardized.

**A · 4** · ES 0:24–0:32 · EN 0:25–0:33

> **ES** — La clasificación final se reduce de siete variantes a dos estatus: positivo o negativo, usando un mapeo explícito.
>
> **EN** — The final classification is reduced from seven variants to two statuses: positive or negative, using an explicit mapping.

**B · 5** · ES 0:32–0:40 · EN 0:33–0:39

> **ES** — Los bloques se concatenan en modo append en un único archivo consolidado, manteniendo siempre el mismo orden de columnas.
>
> **EN** — The blocks are appended to a single consolidated file, always keeping the same column order.

---

## 04 · Del registro clínico a la etiqueta / From clinical record to label

**Duración / Duration:** ES 0:42 · EN 0:41 · **Turnos / Turns:** A 3 · B 2

**A · 1** · ES 0:00–0:07 · EN 0:00–0:06

> **ES** — Para el modelo no usamos todos los registros, sino solo los casos confirmados de COVID-19.
>
> **EN** — For the model we do not use every record, only confirmed COVID-19 cases.

**B · 2** · ES 0:07–0:14 · EN 0:06–0:13

> **ES** — La variable objetivo es la hospitalización: uno si el paciente fue hospitalizado y cero si fue ambulatorio.
>
> **EN** — The target variable is hospitalization: one if the patient was hospitalized and zero if outpatient.

**A · 3** · ES 0:14–0:26 · EN 0:13–0:24

> **ES** — Como predictores usamos once variables clínicas: edad, sexo y nueve comorbilidades, como diabetes, hipertensión, obesidad, enfermedad renal crónica o tabaquismo.
>
> **EN** — As predictors we use eleven clinical variables: age, sex and nine comorbidities such as diabetes, hypertension, obesity, chronic kidney disease and smoking.

**B · 4** · ES 0:26–0:35 · EN 0:24–0:33

> **ES** — La tasa de hospitalización es de nueve punto uno por ciento, así que hay un fuerte desbalance de clases; por eso el modelo usa pesos balanceados.
>
> **EN** — The hospitalization rate is nine point one percent, so the classes are strongly imbalanced; that is why the model uses balanced class weights.

**A · 5** · ES 0:35–0:42 · EN 0:33–0:41

> **ES** — También se valida que las edades estén entre cero y ciento quince años y que las comorbilidades tengan códigos binarios válidos.
>
> **EN** — The pipeline also checks that ages are between zero and one hundred fifteen and that comorbidities have valid binary codes.

---

## 05 · El modelo y sus métricas / The model and its metrics

**Duración / Duration:** ES 0:45 · EN 0:43 · **Turnos / Turns:** A 2 · B 3

**B · 1** · ES 0:00–0:11 · EN 0:00–0:10

> **ES** — El entrenamiento está en train_model punto py. Dividimos los datos en ochenta por ciento para entrenar y veinte por ciento para probar, de forma estratificada.
>
> **EN** — Training lives in train model dot py. We split the data into eighty percent for training and twenty percent for testing, in a stratified way.

**A · 2** · ES 0:11–0:18 · EN 0:10–0:16

> **ES** — El modelo es una regresión logística precedida por un escalador estándar, dentro de un pipeline de Scikit-Learn.
>
> **EN** — The model is a logistic regression preceded by a standard scaler, inside a Scikit-Learn pipeline.

**B · 3** · ES 0:18–0:25 · EN 0:16–0:24

> **ES** — Elegimos regresión logística por su interpretabilidad, su rapidez y su buen desempeño en datos tabulares clínicos.
>
> **EN** — We chose logistic regression for its interpretability, its speed and its strong performance on tabular clinical data.

**A · 4** · ES 0:25–0:36 · EN 0:24–0:35

> **ES** — En el conjunto de prueba obtiene ochenta y cuatro punto cinco seis por ciento de exactitud, setenta y tres punto veintitrés por ciento de recall y un ROC-AUC de ochenta y cuatro punto setenta y nueve.
>
> **EN** — On the test set it reaches eighty-four point five six percent accuracy, seventy-three point two three percent recall and a ROC-AUC of eighty-four point seven nine.

**B · 5** · ES 0:36–0:45 · EN 0:35–0:43

> **ES** — El recall alto es clave en tamizaje: detecta casi tres de cada cuatro hospitalizaciones reales, a costa de una precisión menor.
>
> **EN** — High recall matters in screening: it catches almost three out of four actual hospitalizations, at the cost of lower precision.

---

## 06 · Qué pesa en la decisión / What drives the decision

**Duración / Duration:** ES 0:33 · EN 0:32 · **Turnos / Turns:** A 2 · B 2

**A · 1** · ES 0:00–0:07 · EN 0:00–0:06

> **ES** — Al ser un modelo lineal, podemos leer sus coeficientes estandarizados como el peso de cada variable.
>
> **EN** — Because it is a linear model, we can read its standardized coefficients as the weight of each variable.

**B · 2** · ES 0:07–0:13 · EN 0:06–0:12

> **ES** — La edad es, por mucho, el factor más importante, con un peso de cero punto setenta y cuatro.
>
> **EN** — Age is by far the most important factor, with a weight of zero point seventy-four.

**A · 3** · ES 0:13–0:25 · EN 0:12–0:24

> **ES** — Le siguen diabetes, enfermedad renal crónica, hipertensión y sexo masculino; después inmunosupresión, enfermedad cardiovascular, EPOC, obesidad, asma y tabaquismo.
>
> **EN** — It is followed by diabetes, chronic kidney disease, hypertension and male sex; then immunosuppression, cardiovascular disease, COPD, obesity, asthma and smoking.

**B · 4** · ES 0:25–0:33 · EN 0:24–0:32

> **ES** — Estos pesos describen asociación dentro del modelo, no causalidad; son una herramienta de apoyo, no un diagnóstico.
>
> **EN** — These weights describe association within the model, not causation; they are a support tool, not a diagnosis.

---

## 07 · La API y el dashboard / The API and the dashboard

**Duración / Duration:** ES 0:40 · EN 0:41 · **Turnos / Turns:** A 3 · B 2

**A · 1** · ES 0:00–0:06 · EN 0:00–0:06

> **ES** — El modelo entrenado se guarda con joblib, junto con un archivo metrics punto json.
>
> **EN** — The trained model is saved with joblib, together with a metrics dot json file.

**B · 2** · ES 0:06–0:17 · EN 0:06–0:17

> **ES** — La aplicación Flask carga ambos artefactos y expone cuatro rutas: health para el chequeo de salud, la página principal con el dashboard, metrics con las métricas y predict para la inferencia.
>
> **EN** — The Flask application loads both artifacts and exposes four routes: health for the health check, the main page with the dashboard, metrics for the metrics, and predict for inference.

**A · 3** · ES 0:17–0:25 · EN 0:17–0:25

> **ES** — El dashboard muestra los indicadores del dataset, la matriz de confusión, los pesos de las variables y un simulador interactivo.
>
> **EN** — The dashboard shows the dataset indicators, the confusion matrix, the variable weights and an interactive simulator.

**B · 4** · ES 0:25–0:34 · EN 0:25–0:35

> **ES** — El simulador envía edad, sexo y comorbilidades; la API valida los datos y devuelve la probabilidad de hospitalización y el nivel de riesgo.
>
> **EN** — The simulator sends age, sex and comorbidities; the API validates the data and returns the hospitalization probability and the risk level.

**A · 5** · ES 0:34–0:40 · EN 0:35–0:41

> **ES** — En producción, Gunicorn sirve la aplicación con dos workers en el puerto cinco mil.
>
> **EN** — In production, Gunicorn serves the application with two workers on port five thousand.

---

## 08 · Docker: un artefacto reproducible / Docker: a reproducible artifact

**Duración / Duration:** ES 0:38 · EN 0:38 · **Turnos / Turns:** A 2 · B 3

**B · 1** · ES 0:00–0:04 · EN 0:00–0:04

> **ES** — Docker garantiza que todo funcione igual en cualquier máquina.
>
> **EN** — Docker makes everything work the same on any machine.

**A · 2** · ES 0:04–0:12 · EN 0:04–0:12

> **ES** — La imagen parte de Python tres punto once slim, instala las dependencias y copia el código, los tests y los modelos.
>
> **EN** — The image starts from Python three point eleven slim, installs the dependencies and copies the code, the tests and the models.

**B · 3** · ES 0:12–0:20 · EN 0:12–0:21

> **ES** — Si el CSV consolidado está presente y el modelo aún no existe, el build entrena automáticamente durante la construcción de la imagen.
>
> **EN** — If the consolidated CSV is present and the model does not exist yet, the build trains automatically while the image is being built.

**A · 4** · ES 0:20–0:29 · EN 0:21–0:29

> **ES** — El contenedor expone el puerto cinco mil, ejecuta Gunicorn y declara un health check que consulta la ruta health cada treinta segundos.
>
> **EN** — The container exposes port five thousand, runs Gunicorn and declares a health check that calls the health route every thirty seconds.

**B · 5** · ES 0:29–0:38 · EN 0:29–0:38

> **ES** — Con Docker Compose se publica el puerto, se montan los volúmenes de modelos y CSV, se define la entidad cero uno y se reinicia el servicio si falla.
>
> **EN** — Docker Compose publishes the port, mounts the model and CSV volumes, sets the state to zero one and restarts the service if it fails.

---

## 09 · CI/CD: cada push validado / CI/CD: every push validated

**Duración / Duration:** ES 0:34 · EN 0:35 · **Turnos / Turns:** A 2 · B 3

**A · 1** · ES 0:00–0:07 · EN 0:00–0:07

> **ES** — La integración y entrega continua están definidas para dos plataformas: GitHub Actions y Jenkins.
>
> **EN** — Continuous integration and delivery are defined for two platforms: GitHub Actions and Jenkins.

**B · 2** · ES 0:07–0:15 · EN 0:07–0:15

> **ES** — En cada push a main, el pipeline instala dependencias, ejecuta la suite de Pytest y genera artefactos de modelo con datos de prueba.
>
> **EN** — On every push to main, the pipeline installs dependencies, runs the Pytest suite and generates model artifacts from sample data.

**A · 3** · ES 0:15–0:21 · EN 0:15–0:21

> **ES** — Después construye la imagen Docker y levanta un contenedor temporal para probar la ruta health.
>
> **EN** — It then builds the Docker image and starts a temporary container to test the health route.

**B · 4** · ES 0:21–0:28 · EN 0:21–0:28

> **ES** — En Jenkins, además se detiene el contenedor anterior, se despliega el nuevo y se valida con un smoke test.
>
> **EN** — In Jenkins, it also stops the previous container, deploys the new one and validates it with a smoke test.

**B · 5** · ES 0:28–0:34 · EN 0:28–0:35

> **ES** — Si cualquier etapa falla, el pipeline se detiene: solo llega a producción lo que pasa pruebas.
>
> **EN** — If any stage fails, the pipeline stops: only what passes the tests reaches production.

---

## 10 · Cierre y cómo ejecutarlo / Wrap-up and how to run it

**Duración / Duration:** ES 0:42 · EN 0:40 · **Turnos / Turns:** A 3 · B 2

**A · 1** · ES 0:00–0:13 · EN 0:00–0:12

> **ES** — Así queda el flujo completo: CSV crudos, ETL por bloques, dataset consolidado, entrenamiento, artefactos, API y dashboard, contenedor y CI/CD.
>
> **EN** — So this is the complete flow: raw CSVs, chunked ETL, consolidated dataset, training, artifacts, API and dashboard, container and CI/CD.

**B · 2** · ES 0:13–0:19 · EN 0:12–0:19

> **ES** — Para ejecutarlo localmente basta con levantar los servicios con Docker Compose y abrir localhost cinco mil.
>
> **EN** — To run it locally, just start the services with Docker Compose and open localhost five thousand.

**B · 3** · ES 0:19–0:26 · EN 0:19–0:25

> **ES** — El repositorio incluye pruebas de extremo a extremo que validan limpieza, entrenamiento y endpoints.
>
> **EN** — The repository includes end-to-end tests that validate cleaning, training and the endpoints.

**A · 4** · ES 0:26–0:34 · EN 0:25–0:33

> **ES** — Este proyecto es una demostración académica de ingeniería de machine learning; no sustituye el juicio de un profesional de la salud.
>
> **EN** — This project is an academic machine-learning engineering demo; it does not replace the judgment of a healthcare professional.

**A · 5** · ES 0:34–0:42 · EN 0:33–0:40

> **ES** — COVID-19 ML: de datos crudos a una decisión informada, con calidad y automatización en cada etapa.
>
> **EN** — COVID-19 ML: from raw data to an informed decision, with quality and automation at every stage.

---

## Guiones individuales / Individual cue sheets

- `guion-speaker-a.md` — solo las intervenciones de Speaker A.
- `guion-speaker-b.md` — solo las intervenciones de Speaker B.

## Notas de producción / Production notes

- Este reparto es una propuesta equilibrada: 24 segmentos por voz y aproximadamente la mitad de la duración para cada speaker.
- Para grabar una versión de dos voces, genera un clip por segmento con la voz asignada y vuelve a inyectar el audio en el HTML.
- Los tiempos provienen de los MP3 incrustados; en vivo pueden variar algunos segundos.
- Si se cambia el orden de las intervenciones, ajusta también los tiempos y las pausas.
