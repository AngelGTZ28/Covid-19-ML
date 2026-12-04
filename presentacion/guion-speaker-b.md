# Speaker B · COVID-19-ML

**Guion individual / Individual script** · Aguascalientes · 10 escenas / 10 scenes

Eres **Speaker B**: entras en los detalles técnicos, las cifras y las herramientas. Entras en 24 de los 48 segmentos.

You are **Speaker B**: you cover the technical details, numbers and tools. You take 24 of the 48 segments.

**Total:** 24 segmentos · ES 3:08 · EN 3:05

Los tiempos son el inicio y el fin de tu intervención dentro de cada escena. La otra voz aparece marcada como contexto.

---

## 01 · Introducción / Introduction

**Escena / Scene:** ES 0:34 · EN 0:31

**Entrada / Entry:** entras en el segmento 2, después de Speaker A. / You enter at segment 2, after Speaker A.

**Segmento 2** · ES 0:11–0:23 · EN 0:10–0:20

**ES:** El recorrido completo: extracción y limpieza de datos, entrenamiento de un modelo, una API con dashboard web, empaquetado con Docker y automatización con CI/CD.

**EN:** The full journey: data extraction and cleaning, model training, an API with a web dashboard, Docker packaging and CI/CD automation.

*Después interviene Speaker A; vuelves en el segmento 4.*

**Segmento 4** · ES 0:29–0:34 · EN 0:25–0:31

**ES:** Acompáñanos a ver cómo cada pieza encaja, con las cifras reales del proyecto.

**EN:** Join us to see how every piece fits together, using the project's real numbers.

*Fin de tus intervenciones en esta escena.*

---

## 02 · El problema y los datos / The problem and the data

**Escena / Scene:** ES 0:41 · EN 0:42

**Entrada / Entry:** entras en el segmento 2, después de Speaker A. / You enter at segment 2, after Speaker A.

**Segmento 2** · ES 0:09–0:15 · EN 0:09–0:14

**ES:** En total, cerca de tres gigabytes de registros clínicos y sociodemográficos.

**EN:** That is about three gigabytes of clinical and sociodemographic records in total.

*Después interviene Speaker A; vuelves en el segmento 4.*

**Segmento 4** · ES 0:23–0:32 · EN 0:22–0:32

**ES:** Tras el filtro quedan doscientos setenta y un mil setenta y cinco registros; de ellos, ciento once mil doscientos setenta y uno son casos positivos.

**EN:** After filtering, two hundred seventy-one thousand and seventy-five records remain; of these, one hundred eleven thousand two hundred seventy-one are positive cases.

*Fin de tus intervenciones en esta escena.*

---

## 03 · ETL: consolidar sin agotar la memoria / ETL: consolidate without exhausting memory

**Escena / Scene:** ES 0:40 · EN 0:39

**Entrada / Entry:** abres la escena. / You open the scene.

**Segmento 1** · ES 0:00–0:06 · EN 0:00–0:05

**ES:** La primera etapa es el ETL, implementado en el archivo cleaning punto py.

**EN:** The first stage is the ETL, implemented in the cleaning dot py file.

*Después interviene Speaker A; vuelves en el segmento 3.*

**Segmento 3** · ES 0:16–0:24 · EN 0:16–0:25

**ES:** Cada bloque se filtra por entidad, se le quitan columnas que no aportan y se homologan los nombres que cambiaron a partir de dos mil veinticuatro.

**EN:** Each block is filtered by state, unused columns are dropped, and column names that changed from twenty twenty-four onward are standardized.

*Después interviene Speaker A; vuelves en el segmento 5.*

**Segmento 5** · ES 0:32–0:40 · EN 0:33–0:39

**ES:** Los bloques se concatenan en modo append en un único archivo consolidado, manteniendo siempre el mismo orden de columnas.

**EN:** The blocks are appended to a single consolidated file, always keeping the same column order.

*Fin de tus intervenciones en esta escena.*

---

## 04 · Del registro clínico a la etiqueta / From clinical record to label

**Escena / Scene:** ES 0:42 · EN 0:41

**Entrada / Entry:** entras en el segmento 2, después de Speaker A. / You enter at segment 2, after Speaker A.

**Segmento 2** · ES 0:07–0:14 · EN 0:06–0:13

**ES:** La variable objetivo es la hospitalización: uno si el paciente fue hospitalizado y cero si fue ambulatorio.

**EN:** The target variable is hospitalization: one if the patient was hospitalized and zero if outpatient.

*Después interviene Speaker A; vuelves en el segmento 4.*

**Segmento 4** · ES 0:26–0:35 · EN 0:24–0:33

**ES:** La tasa de hospitalización es de nueve punto uno por ciento, así que hay un fuerte desbalance de clases; por eso el modelo usa pesos balanceados.

**EN:** The hospitalization rate is nine point one percent, so the classes are strongly imbalanced; that is why the model uses balanced class weights.

*Fin de tus intervenciones en esta escena.*

---

## 05 · El modelo y sus métricas / The model and its metrics

**Escena / Scene:** ES 0:45 · EN 0:43

**Entrada / Entry:** abres la escena. / You open the scene.

**Segmento 1** · ES 0:00–0:11 · EN 0:00–0:10

**ES:** El entrenamiento está en train_model punto py. Dividimos los datos en ochenta por ciento para entrenar y veinte por ciento para probar, de forma estratificada.

**EN:** Training lives in train model dot py. We split the data into eighty percent for training and twenty percent for testing, in a stratified way.

*Después interviene Speaker A; vuelves en el segmento 3.*

**Segmento 3** · ES 0:18–0:25 · EN 0:16–0:24

**ES:** Elegimos regresión logística por su interpretabilidad, su rapidez y su buen desempeño en datos tabulares clínicos.

**EN:** We chose logistic regression for its interpretability, its speed and its strong performance on tabular clinical data.

*Después interviene Speaker A; vuelves en el segmento 5.*

**Segmento 5** · ES 0:36–0:45 · EN 0:35–0:43

**ES:** El recall alto es clave en tamizaje: detecta casi tres de cada cuatro hospitalizaciones reales, a costa de una precisión menor.

**EN:** High recall matters in screening: it catches almost three out of four actual hospitalizations, at the cost of lower precision.

*Fin de tus intervenciones en esta escena.*

---

## 06 · Qué pesa en la decisión / What drives the decision

**Escena / Scene:** ES 0:33 · EN 0:32

**Entrada / Entry:** entras en el segmento 2, después de Speaker A. / You enter at segment 2, after Speaker A.

**Segmento 2** · ES 0:07–0:13 · EN 0:06–0:12

**ES:** La edad es, por mucho, el factor más importante, con un peso de cero punto setenta y cuatro.

**EN:** Age is by far the most important factor, with a weight of zero point seventy-four.

*Después interviene Speaker A; vuelves en el segmento 4.*

**Segmento 4** · ES 0:25–0:33 · EN 0:24–0:32

**ES:** Estos pesos describen asociación dentro del modelo, no causalidad; son una herramienta de apoyo, no un diagnóstico.

**EN:** These weights describe association within the model, not causation; they are a support tool, not a diagnosis.

*Fin de tus intervenciones en esta escena.*

---

## 07 · La API y el dashboard / The API and the dashboard

**Escena / Scene:** ES 0:40 · EN 0:41

**Entrada / Entry:** entras en el segmento 2, después de Speaker A. / You enter at segment 2, after Speaker A.

**Segmento 2** · ES 0:06–0:17 · EN 0:06–0:17

**ES:** La aplicación Flask carga ambos artefactos y expone cuatro rutas: health para el chequeo de salud, la página principal con el dashboard, metrics con las métricas y predict para la inferencia.

**EN:** The Flask application loads both artifacts and exposes four routes: health for the health check, the main page with the dashboard, metrics for the metrics, and predict for inference.

*Después interviene Speaker A; vuelves en el segmento 4.*

**Segmento 4** · ES 0:25–0:34 · EN 0:25–0:35

**ES:** El simulador envía edad, sexo y comorbilidades; la API valida los datos y devuelve la probabilidad de hospitalización y el nivel de riesgo.

**EN:** The simulator sends age, sex and comorbidities; the API validates the data and returns the hospitalization probability and the risk level.

*Fin de tus intervenciones en esta escena.*

---

## 08 · Docker: un artefacto reproducible / Docker: a reproducible artifact

**Escena / Scene:** ES 0:38 · EN 0:38

**Entrada / Entry:** abres la escena. / You open the scene.

**Segmento 1** · ES 0:00–0:04 · EN 0:00–0:04

**ES:** Docker garantiza que todo funcione igual en cualquier máquina.

**EN:** Docker makes everything work the same on any machine.

*Después interviene Speaker A; vuelves en el segmento 3.*

**Segmento 3** · ES 0:12–0:20 · EN 0:12–0:21

**ES:** Si el CSV consolidado está presente y el modelo aún no existe, el build entrena automáticamente durante la construcción de la imagen.

**EN:** If the consolidated CSV is present and the model does not exist yet, the build trains automatically while the image is being built.

*Después interviene Speaker A; vuelves en el segmento 5.*

**Segmento 5** · ES 0:29–0:38 · EN 0:29–0:38

**ES:** Con Docker Compose se publica el puerto, se montan los volúmenes de modelos y CSV, se define la entidad cero uno y se reinicia el servicio si falla.

**EN:** Docker Compose publishes the port, mounts the model and CSV volumes, sets the state to zero one and restarts the service if it fails.

*Fin de tus intervenciones en esta escena.*

---

## 09 · CI/CD: cada push validado / CI/CD: every push validated

**Escena / Scene:** ES 0:34 · EN 0:35

**Entrada / Entry:** entras en el segmento 2, después de Speaker A. / You enter at segment 2, after Speaker A.

**Segmento 2** · ES 0:07–0:15 · EN 0:07–0:15

**ES:** En cada push a main, el pipeline instala dependencias, ejecuta la suite de Pytest y genera artefactos de modelo con datos de prueba.

**EN:** On every push to main, the pipeline installs dependencies, runs the Pytest suite and generates model artifacts from sample data.

*Después interviene Speaker A; vuelves en el segmento 4.*

**Segmento 4** · ES 0:21–0:28 · EN 0:21–0:28

**ES:** En Jenkins, además se detiene el contenedor anterior, se despliega el nuevo y se valida con un smoke test.

**EN:** In Jenkins, it also stops the previous container, deploys the new one and validates it with a smoke test.

*Turno seguido: continúas en el segmento 5.*

**Segmento 5** · ES 0:28–0:34 · EN 0:28–0:35

**ES:** Si cualquier etapa falla, el pipeline se detiene: solo llega a producción lo que pasa pruebas.

**EN:** If any stage fails, the pipeline stops: only what passes the tests reaches production.

*Fin de tus intervenciones en esta escena.*

---

## 10 · Cierre y cómo ejecutarlo / Wrap-up and how to run it

**Escena / Scene:** ES 0:42 · EN 0:40

**Entrada / Entry:** entras en el segmento 2, después de Speaker A. / You enter at segment 2, after Speaker A.

**Segmento 2** · ES 0:13–0:19 · EN 0:12–0:19

**ES:** Para ejecutarlo localmente basta con levantar los servicios con Docker Compose y abrir localhost cinco mil.

**EN:** To run it locally, just start the services with Docker Compose and open localhost five thousand.

*Turno seguido: continúas en el segmento 3.*

**Segmento 3** · ES 0:19–0:26 · EN 0:19–0:25

**ES:** El repositorio incluye pruebas de extremo a extremo que validan limpieza, entrenamiento y endpoints.

**EN:** The repository includes end-to-end tests that validate cleaning, training and the endpoints.

*Fin de tus intervenciones en esta escena.*

---

## Notas / Notes

- Respeta las pausas al cambiar de voz: 0.3–0.5 s son suficientes.
- Si una frase te queda larga, córtala en la coma más cercana, no a mitad de una idea.
- El guion combinado con las dos voces está en `guion-dos-speakers.md`.
