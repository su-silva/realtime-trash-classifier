# Robustez y despliegue

## Evaluación ante perturbaciones

El notebook [`eval/robustez.ipynb`](../eval/robustez.ipynb) evalúa EfficientNetB0 sobre imágenes de prueba con perturbaciones sintéticas: ruido gaussiano, desenfoque por promedio espacial, cambios de brillo y rotación. Los datos se recortan al rango `[0, 1]` después de aplicar ruido o brillo.

Resultados guardados en [`eval/robustez_resultados.csv`](../eval/robustez_resultados.csv):

| Perturbación | Nivel | Accuracy |
|---|---:|---:|
| Sin perturbación | — | 87.50% |
| Ruido gaussiano (σ) | 0.05 | 78.13% |
| Ruido gaussiano (σ) | 0.10 | 70.31% |
| Ruido gaussiano (σ) | 0.20 | 60.16% |
| Desenfoque (kernel) | 3 | 89.06% |
| Desenfoque (kernel) | 5 | 85.94% |
| Desenfoque (kernel) | 7 | 78.13% |
| Brillo (factor) | 0.5 | 82.03% |
| Brillo (factor) | 1.5 | 83.59% |
| Brillo (factor) | 2.0 | 75.00% |
| Rotación | 10° | 88.28% |
| Rotación | 20° | 85.94% |
| Rotación | 30° | 87.50% |

El ruido fuerte y el cambio de brillo a factor 2.0 causaron las caídas más pronunciadas en estos resultados. Que una perturbación dé una accuracy algo mayor que la línea base no implica que mejore de forma general el modelo: hay variabilidad de muestreo y el ensayo no incluye intervalos de confianza.

### Diferencia entre el notebook y el CSV

El Markdown y el código actual del notebook describen una submuestra de 128 imágenes (`N_SUBSET = 128`), pero varios valores del CSV cambian en incrementos de `1/256` (por ejemplo, 0.6015625), que no son compatibles con accuracy calculada sobre 128 imágenes. Por ello, no se puede afirmar el tamaño de muestra que produjo el CSV sin volver a ejecutar y guardar juntos el código, la submuestra y los resultados. Trata la tabla como una evaluación exploratoria, no como una estimación definitiva.

Esta evaluación perturbó imágenes del mismo dataset; no reemplaza una prueba con cámaras, materiales y entornos independientes. La línea base de este experimento (87.50%) tampoco es directamente intercambiable con el 84.90% del test reportado en el notebook de entrenamiento, porque las evaluaciones no usan necesariamente la misma muestra.

## Auditoría de subgrupos

La [auditoría de subgrupos](../eval/auditoria_subgrupos.ipynb) calcula métricas por brillo, contraste, colorido y clase real. Los grupos visuales se definen por la mediana de la muestra. Es un análisis exploratorio de proxies, no una certificación de equidad; su interpretación y resultados se detallan en [interpretabilidad.md](interpretabilidad.md).

## Despliegue disponible

- [`app/app.py`](../app/app.py) ofrece una interfaz Gradio para transmitir desde la cámara o subir una imagen.
- Si el archivo `models/efficientnet_best.keras` no existe, la app descarga el checkpoint desde [`yaque1/trashnet-efficientnet`](https://huggingface.co/yaque1/trashnet-efficientnet).
- El servicio se inicia localmente con `python app/app.py`; el repositorio no configura una API alojada, escalado automático, monitoreo ni una infraestructura de producción.
- El notebook reporta 5.52 ms/imagen para EfficientNetB0 en un benchmark por batches. No es una medición de extremo a extremo de la cámara, la app web o la latencia en el hardware del usuario.

## Preprocesamiento: verificación requerida

El pipeline de entrenamiento normaliza las imágenes a `[0, 1]` y el modelo incorpora `Rescaling(255.0)` antes de EfficientNetB0. La app actual convierte y redimensiona la imagen, pero entrega valores `[0, 255]` al modelo. Esto no coincide con la entrada documentada durante el entrenamiento y puede alterar las predicciones. Antes de confiar en la demo, alinea el preprocesamiento de entrenamiento e inferencia y vuelve a medir accuracy por clase y con capturas reales.

## Recomendaciones antes de un despliegue real

1. Corregir y probar el preprocesamiento con los mismos ejemplos en entrenamiento y en inferencia.
2. Repetir la evaluación de robustez con tamaño de muestra, semilla, versiones y resultados guardados de forma consistente.
3. Evaluar con imágenes independientes del entorno de uso, además del test de TrashNet.
4. Reportar métricas por clase, matrices de confusión, latencia de extremo a extremo y variabilidad entre dispositivos.
5. Mantener revisión humana; el clasificador no determina las reglas locales de reciclaje.
6. Definir explícitamente privacidad, retención y acceso a imágenes si se usa una cámara o se despliega fuera del equipo local.