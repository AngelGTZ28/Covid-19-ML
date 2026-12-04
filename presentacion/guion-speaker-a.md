# Speaker A · COVID-19-ML

**Guion individual / Individual script** · Aguascalientes · 10 escenas / 10 scenes

Eres **Speaker A**: abres el video, presentas el contexto y cierras con la idea final. Entras en 24 de los 48 segmentos.

You are **Speaker A**: you open the video, frame the context and close with the final idea. You take 24 of the 48 segments.

**Total:** 24 segmentos · ES 3:21 · EN 3:18

Los tiempos son el inicio y el fin de tu intervención dentro de cada escena. La otra voz aparece marcada como contexto.

---

## 01 · Introducción / Introduction

**Escena / Scene:** ES 0:34 · EN 0:31

**Entrada / Entry:** abres la escena. / You open the scene.

**Segmento 1** · ES 0:00–0:11 · EN 0:00–0:10

**ES:** Este es COVID-19 ML: un proyecto de extremo a extremo que convierte seis años de datos abiertos de COVID-19 en México en una predicción de riesgo de hospitalización.

**EN:** This is COVID-19 ML: an end-to-end project that turns six years of open COVID-19 data from Mexico into a hospitalization risk prediction.

*Después interviene Speaker B; vuelves en el segmento 3.*

**Segmento 3** · ES 0:23–0:29 · EN 0:20–0:25

**ES:** Todo enfocado en una sola entidad: Aguascalientes, clave cero uno.

**EN:** Everything focuses on a single state: Aguascalientes, key zero one.

*Fin de tus intervenciones en esta escena.*

---

## 02 · El problema y los datos / The problem and the data

**Escena / Scene:** ES 0:41 · EN 0:42

**Entrada / Entry:** abres la escena. / You open the scene.

**Segmento 1** · ES 0:00–0:09 · EN 0:00–0:09

**ES:** El punto de partida son los archivos CSV publicados por la Secretaría de Salud: un archivo por año, de dos mil veinte a dos mil veinticinco.

**EN:** The starting point is the CSV files published by the Ministry of Health: one file per year, from twenty twenty to twenty twenty-five.

*Después interviene Speaker B; vuelves en el segmento 3.*

**Segmento 3** · ES 0:15–0:23 · EN 0:14–0:22

**ES:** En lugar de cargar todo el país, el pipeline filtra la entidad de estudio: Aguascalientes, con la clave cero uno.

**EN:** Instead of loading the whole country, the pipeline filters the state under study: Aguascalientes, key zero one.

*Después interviene Speaker B; vuelves en el segmento 5.*

**Segmento 5** · ES 0:32–0:41 · EN 0:32–0:42

**ES:** Después de validar edad, sexo, tipo de paciente y comorbilidades, quedan ciento diez mil cuatrocientos treinta y tres muestras útiles para machine learning.

**EN:** After validating age, sex, patient type and comorbidities, one hundred ten thousand four hundred thirty-three samples are left for machine learning.

*Fin de tus intervenciones en esta escena.*

---

## 03 · ETL: consolidar sin agotar la memoria / ETL: consolidate without exhausting memory

**Escena / Scene:** ES 0:40 · EN 0:39

**Entrada / Entry:** entras en el segmento 2, después de Speaker B. / You enter at segment 2, after Speaker B.

**Segmento 2** · ES 0:06–0:16 · EN 0:05–0:16

**ES:** El script descubre recursivamente todos los CSV y los ordena por año. Luego los lee por bloques de doscientas mil filas para no agotar la memoria RAM.

**EN:** The script recursively discovers every CSV and sorts them by year. It then reads them in blocks of two hundred thousand rows so memory is never exhausted.

*Después interviene Speaker B; vuelves en el segmento 4.*

**Segmento 4** · ES 0:24–0:32 · EN 0:25–0:33

**ES:** La clasificación final se reduce de siete variantes a dos estatus: positivo o negativo, usando un mapeo explícito.

**EN:** The final classification is reduced from seven variants to two statuses: positive or negative, using an explicit mapping.

*Fin de tus intervenciones en esta escena.*

---

## 04 · Del registro clínico a la etiqueta / From clinical record to label

**Escena / Scene:** ES 0:42 · EN 0:41

**Entrada / Entry:** abres la escena. / You open the scene.

**Segmento 1** · ES 0:00–0:07 · EN 0:00–0:06

**ES:** Para el modelo no usamos todos los registros, sino solo los casos confirmados de COVID-19.

**EN:** For the model we do not use every record, only confirmed COVID-19 cases.

*Después interviene Speaker B; vuelves en el segmento 3.*

**Segmento 3** · ES 0:14–0:26 · EN 0:13–0:24

**ES:** Como predictores usamos once variables clínicas: edad, sexo y nueve comorbilidades, como diabetes, hipertensión, obesidad, enfermedad renal crónica o tabaquismo.

**EN:** As predictors we use eleven clinical variables: age, sex and nine comorbidities such as diabetes, hypertension, obesity, chronic kidney disease and smoking.

*Después interviene Speaker B; vuelves en el segmento 5.*

**Segmento 5** · ES 0:35–0:42 · EN 0:33–0:41

**ES:** También se valida que las edades estén entre cero y ciento quince años y que las comorbilidades tengan códigos binarios válidos.

**EN:** The pipeline also checks that ages are between zero and one hundred fifteen and that comorbidities have valid binary codes.

*Fin de tus intervenciones en esta escena.*

---

## 05 · El modelo y sus métricas / The model and its metrics

**Escena / Scene:** ES 0:45 · EN 0:43

**Entrada / Entry:** entras en el segmento 2, después de Speaker B. / You enter at segment 2, after Speaker B.

**Segmento 2** · ES 0:11–0:18 · EN 0:10–0:16

**ES:** El modelo es una regresión logística precedida por un escalador estándar, dentro de un pipeline de Scikit-Learn.

**EN:** The model is a logistic regression preceded by a standard scaler, inside a Scikit-Learn pipeline.

*Después interviene Speaker B; vuelves en el segmento 4.*

**Segmento 4** · ES 0:25–0:36 · EN 0:24–0:35

**ES:** En el conjunto de prueba obtiene ochenta y cuatro punto cinco seis por ciento de exactitud, setenta y tres punto veintitrés por ciento de recall y un ROC-AUC de ochenta y cuatro punto setenta y nueve.

**EN:** On the test set it reaches eighty-four point five six percent accuracy, seventy-three point two three percent recall and a ROC-AUC of eighty-four point seven nine.

*Fin de tus intervenciones en esta escena.*

---

## 06 · Qué pesa en la decisión / What drives the decision

**Escena / Scene:** ES 0:33 · EN 0:32

**Entrada / Entry:** abres la escena. / You open the scene.

**Segmento 1** · ES 0:00–0:07 · EN 0:00–0:06

**ES:** Al ser un modelo lineal, podemos leer sus coeficientes estandarizados como el peso de cada variable.

**EN:** Because it is a linear model, we can read its standardized coefficients as the weight of each variable.

*Después interviene Speaker B; vuelves en el segmento 3.*

**Segmento 3** · ES 0:13–0:25 · EN 0:12–0:24

**ES:** Le siguen diabetes, enfermedad renal crónica, hipertensión y sexo masculino; después inmunosupresión, enfermedad cardiovascular, EPOC, obesidad, asma y tabaquismo.

**EN:** It is followed by diabetes, chronic kidney disease, hypertension and male sex; then immunosuppression, cardiovascular disease, COPD, obesity, asthma and smoking.

*Fin de tus intervenciones en esta escena.*

---

## 07 · La API y el dashboard / The API and the dashboard

**Escena / Scene:** ES 0:40 · EN 0:41

**Entrada / Entry:** abres la escena. / You open the scene.

**Segmento 1** · ES 0:00–0:06 · EN 0:00–0:06

**ES:** El modelo entrenado se guarda con joblib, junto con un archivo metrics punto json.

**EN:** The trained model is saved with joblib, together with a metrics dot json file.

*Después interviene Speaker B; vuelves en el segmento 3.*

**Segmento 3** · ES 0:17–0:25 · EN 0:17–0:25

**ES:** El dashboard muestra los indicadores del dataset, la matriz de confusión, los pesos de las variables y un simulador interactivo.

**EN:** The dashboard shows the dataset indicators, the confusion matrix, the variable weights and an interactive simulator.

*Después interviene Speaker B; vuelves en el segmento 5.*

**Segmento 5** · ES 0:34–0:40 · EN 0:35–0:41

**ES:** En producción, Gunicorn sirve la aplicación con dos workers en el puerto cinco mil.

**EN:** In production, Gunicorn serves the application with two workers on port five thousand.

*Fin de tus intervenciones en esta escena.*

---

## 08 · Docker: un artefacto reproducible / Docker: a reproducible artifact

**Escena / Scene:** ES 0:38 · EN 0:38

**Entrada / Entry:** entras en el segmento 2, después de Speaker B. / You enter at segment 2, after Speaker B.

**Segmento 2** · ES 0:04–0:12 · EN 0:04–0:12

**ES:** La imagen parte de Python tres punto once slim, instala las dependencias y copia el código, los tests y los modelos.

**EN:** The image starts from Python three point eleven slim, installs the dependencies and copies the code, the tests and the models.

*Después interviene Speaker B; vuelves en el segmento 4.*

**Segmento 4** · ES 0:20–0:29 · EN 0:21–0:29

**ES:** El contenedor expone el puerto cinco mil, ejecuta Gunicorn y declara un health check que consulta la ruta health cada treinta segundos.

**EN:** The container exposes port five thousand, runs Gunicorn and declares a health check that calls the health route every thirty seconds.

*Fin de tus intervenciones en esta escena.*

---

## 09 · CI/CD: cada push validado / CI/CD: every push validated

**Escena / Scene:** ES 0:34 · EN 0:35

**Entrada / Entry:** abres la escena. / You open the scene.

**Segmento 1** · ES 0:00–0:07 · EN 0:00–0:07

**ES:** La integración y entrega continua están definidas para dos plataformas: GitHub Actions y Jenkins.

**EN:** Continuous integration and delivery are defined for two platforms: GitHub Actions and Jenkins.

*Después interviene Speaker B; vuelves en el segmento 3.*

**Segmento 3** · ES 0:15–0:21 · EN 0:15–0:21

**ES:** Después construye la imagen Docker y levanta un contenedor temporal para probar la ruta health.

**EN:** It then builds the Docker image and starts a temporary container to test the health route.

*Fin de tus intervenciones en esta escena.*

---

## 10 · Cierre y cómo ejecutarlo / Wrap-up and how to run it

**Escena / Scene:** ES 0:42 · EN 0:40

**Entrada / Entry:** abres la escena. / You open the scene.

**Segmento 1** · ES 0:00–0:13 · EN 0:00–0:12

**ES:** Así queda el flujo completo: CSV crudos, ETL por bloques, dataset consolidado, entrenamiento, artefactos, API y dashboard, contenedor y CI/CD.

**EN:** So this is the complete flow: raw CSVs, chunked ETL, consolidated dataset, training, artifacts, API and dashboard, container and CI/CD.

*Después interviene Speaker B; vuelves en el segmento 4.*

**Segmento 4** · ES 0:26–0:34 · EN 0:25–0:33

**ES:** Este proyecto es una demostración académica de ingeniería de machine learning; no sustituye el juicio de un profesional de la salud.

**EN:** This project is an academic machine-learning engineering demo; it does not replace the judgment of a healthcare professional.

*Turno seguido: continúas en el segmento 5.*

**Segmento 5** · ES 0:34–0:42 · EN 0:33–0:40

**ES:** COVID-19 ML: de datos crudos a una decisión informada, con calidad y automatización en cada etapa.

**EN:** COVID-19 ML: from raw data to an informed decision, with quality and automation at every stage.

*Fin de tus intervenciones en esta escena.*

---

## Notas / Notes

- Respeta las pausas al cambiar de voz: 0.3–0.5 s son suficientes.
- Si una frase te queda larga, córtala en la coma más cercana, no a mitad de una idea.
- El guion combinado con las dos voces está en `guion-dos-speakers.md`.
