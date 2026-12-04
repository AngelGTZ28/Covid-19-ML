# Presentaciones · COVID-19-ML

El proyecto incluye **dos videos explicativos interactivos** y una **presentación de diapositivas en inglés**, cada uno contenido en un solo archivo sin dependencias externas y funcional sin conexión:

| Formato | Versión | Archivo | Duración |
| --- | --- | --- | --- |
| Video interactivo | Español | `presentacion/index.html` | 6:29 |
| Video interactivo | English | `presentacion/en/index.html` | 6:23 |
| Diapositivas interactivas | English | `presentacion/slides/index.html` | 10 slides |

Los videos usan narración real incrustada (`es-MX-DaliaNeural` y `en-US-AriaNeural`). También incluye guiones: `presentacion/guion-es-en.md` (bilingüe, una voz) y `presentacion/guion-dos-speakers.md` (bilingüe, dos speakers), más los guiones individuales `guion-speaker-a.md` y `guion-speaker-b.md`.

## Cómo abrirlo

- Abre `presentacion/index.html` (video español), `presentacion/en/index.html` (video inglés) o `presentacion/slides/index.html` (diapositivas) directamente en el navegador, o
- sírvelos por HTTP (recomendado para pantalla completa):

```bash
cd presentacion
python3 -m http.server 8000
# Español:     http://localhost:8000
# English:     http://localhost:8000/en/
# Slides:      http://localhost:8000/slides/
```

## Presentación de diapositivas (English)

`slides/index.html` es una presentación interactiva de **10 diapositivas** en inglés, con la misma estructura y cifras que los videos:

1. Cover and project scope.
2. The problem and the data (interactive funnel).
3. ETL in chunks (step-by-step code).
4. From clinical record to label (predictors / target tabs).
5. Model and metrics (clickable metrics and confusion matrix).
6. What drives the decision (feature weights, top 5 toggle).
7. API and dashboard (route selector and response simulator).
8. Docker (animated build walkthrough, copy command).
9. CI/CD (GitHub Actions / Jenkins pipelines with animated run).
10. Recap and how to run it.

Se navega con los botones, los puntos inferiores, el panel **Overview** o el teclado. Está diseñada para escritorio o tablet; en móvil conviene usarla en horizontal.

| Tecla | Acción |
| --- | --- |
| `←` / `→`, `Espacio` | Diapositiva anterior / siguiente |
| `Inicio` / `Fin` | Primera / última diapositiva |
| `O` | Vista general de diapositivas |
| `F` | Pantalla completa |
| `?` | Ayuda de atajos |
| `Esc` | Cerrar la vista general |

## Qué incluyen los videos

- **10 escenas** por versión.
- **Narración con audio real incrustado**: español (`es-MX-DaliaNeural`) e inglés (`en-US-AriaNeural`), sin depender de las voces del sistema ni de internet.
- **Subtítulos** sincronizados con cada segmento narrado.
- Botón de silencio; al silenciar, el video **avanza con un temporizador** interno.
- Controles de reproducción, pausa, escena anterior/siguiente, velocidad y silencio.
- Barra de progreso navegable y lista de capítulos.
- Guion completo descargable en Markdown desde cada versión.
- Guion bilingüe español/inglés en `guion-es-en.md`.
- Diseño 16:9 que se escala al tamaño de la ventana y a pantalla completa.

## Atajos de los videos

| Tecla | Acción |
| --- | --- |
| `Espacio` | Reproducir / pausar |
| `←` / `→` | Escena anterior / siguiente |
| `F` | Pantalla completa |
| `M` | Silenciar / activar narración |
| `Esc` | Cerrar paneles |

## Contenido de las escenas

1. Introducción y alcance del proyecto.
2. Contexto y datos: 6 años de CSV, filtro Aguascalientes.
3. ETL por bloques de 200,000 filas.
4. Variable objetivo, predictores y desbalance de clases.
5. Regresión logística, métricas y matriz de confusión.
6. Interpretabilidad: pesos de las variables.
7. API Flask, dashboard y Gunicorn.
8. Docker y Docker Compose.
9. GitHub Actions y Jenkins.
10. Recapitulación y comandos para ejecutarlo.

## Notas

- El audio viaja dentro de cada `index.html` (unos 3 MB por versión), así que los archivos funcionan sin conexión y sin instalar voces.
- Si tu navegador bloquea la reproducción automática, pulsa el botón de play: el audio arranca tras esa interacción.
- Si necesitas un archivo MP4, puedes grabar la pestaña en pantalla completa con OBS o la grabadora del sistema; el HTML no genera video por sí mismo.
- El contenido y las cifras provienen de `src/cleaning.py`, `src/train_model.py`, `models/metrics.json`, `app/app.py`, `Dockerfile`, `docker-compose.yml`, `.github/workflows/ci-cd.yml` y `Jenkinsfile`.
