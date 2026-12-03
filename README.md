# Clasificador de residuos en tiempo real

## Problema y usuario

Identificar correctamente los residuos reciclables puede ser difícil cuando los materiales tienen apariencias similares. Este proyecto clasifica imágenes de residuos en seis categorías —cartón, vidrio, metal, papel, plástico y basura— y muestra las predicciones en una demo con cámara web o carga de imágenes.

Está dirigido a personas que quieran explorar o probar una herramienta de apoyo para la clasificación visual, por ejemplo en un contexto educativo. Es un prototipo: no sustituye las reglas locales de reciclaje ni la revisión humana.

## Integrantes

- Susana Silva Hernández (autora identificada en el historial del repositorio).

Si el proyecto tiene más integrantes, agréguelos aquí con sus contribuciones.

## Conjunto de datos

Se utilizó **TrashNet**, un conjunto de 2,527 imágenes organizadas en seis clases. La distribución no es uniforme: `paper` es la clase más grande (594 imágenes) y `trash` la más pequeña (137). Para entrenamiento y evaluación se hizo una partición estratificada de 70% entrenamiento, 15% validación y 15% prueba (1,766, 377 y 384 imágenes, respectivamente).

Consulta el [datasheet del conjunto de datos](docs/datasheet.md) y la [fuente de TrashNet en Hugging Face](https://huggingface.co/datasets/garythung/trashnet).

## Arquitectura y justificación

Se compararon MobileNetV2 y EfficientNetB0 mediante transferencia de aprendizaje con pesos preentrenados en ImageNet. Se eligió EfficientNetB0 para la demo por su mayor accuracy de prueba en esta evaluación; MobileNetV2 fue más rápido y pequeño en el benchmark registrado.

```mermaid
flowchart LR
    A[Imagen RGB 224 × 224] --> B[Rescaling]
    B --> C[EfficientNetB0<br/>pesos ImageNet]
    C --> D[Global Average Pooling]
    D --> E[Dropout 0.3]
    E --> F[Dense + Softmax<br/>6 clases]
```

La cabeza de clasificación agrega pocas capas al extractor convolucional preentrenado; el ajuste fino de las últimas 30 capas permite adaptar características visuales a los residuos. Se usaron pesos de clase durante el entrenamiento para mitigar el desbalance del dataset.

## Resultados principales

Resultados registrados en el notebook de entrenamiento. La latencia corresponde al benchmark de ese entorno y puede cambiar según el hardware; no representa una garantía de velocidad en tiempo real en todos los dispositivos.

| Modelo | Accuracy validación | Accuracy prueba | Latencia (ms/imagen) | Parámetros |
|---|---:|---:|---:|---:|
| MobileNetV2 | 81.17% | 79.95% | 3.75 | 2,265,670 |
| EfficientNetB0 (seleccionado) | 86.47% | 84.90% | 5.52 | 4,057,257 |

## Instalación y reproducción

En Windows PowerShell, con Python 3.11, ejecuta estos cinco comandos desde el directorio donde quieras guardar el proyecto:

```powershell
git clone https://github.com/su-silva/realtime-trash-classifier.git
cd realtime-trash-classifier
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

El entrenamiento y las evaluaciones reproducibles están documentados en [notebooks/02_entrenamiento.ipynb](notebooks/02_entrenamiento.ipynb). El notebook descarga TrashNet desde Hugging Face.

## Demo

Con el entorno virtual activado y desde la raíz del repositorio, ejecuta:

```powershell
python app/app.py
```

La aplicación obtiene el modelo de Hugging Face si todavía no está en `models/` y abre Gradio en el navegador.

## Video de respaldo

Pendiente: no se encontró un enlace a un video de respaldo en el repositorio. Agrégalo aquí cuando esté disponible.

## Limitaciones

- TrashNet es pequeño y está desbalanceado; la clase `trash` cuenta con muchas menos imágenes que `paper`.
- El desempeño depende del encuadre, la iluminación, el fondo y la apariencia del objeto. La prueba con imágenes de TrashNet no garantiza el mismo resultado con residuos reales capturados en otros entornos.
- La clasificación se limita a seis clases y no determina si un objeto es reciclable según las normas de una localidad.
- La demo es una prueba de concepto, no un sistema de clasificación industrial. La latencia medida en el notebook depende del hardware y no garantiza rendimiento en otros equipos.
- Antes de redistribuir el conjunto de datos o el modelo, revisa las condiciones aplicables en sus fuentes originales.

## Uso de IA generativa y créditos

Se utilizó un asistente de IA generativa como apoyo para redactar y organizar este README. El contenido técnico se contrastó con los archivos del repositorio; la IA no entrenó ni evaluó el modelo.

Créditos:

- **TrashNet:** [dataset publicado en Hugging Face](https://huggingface.co/datasets/garythung/trashnet).
- **EfficientNetB0 e ImageNet:** arquitectura y pesos preentrenados disponibles mediante [Keras Applications](https://keras.io/api/applications/efficientnet/).
- **Software:** TensorFlow/Keras, Gradio y las demás dependencias declaradas en [requirements.txt](requirements.txt).
