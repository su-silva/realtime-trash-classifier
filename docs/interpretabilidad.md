# Interpretabilidad y auditoría del modelo

## Alcance actual

La interpretación documentada en este proyecto se basa en métricas agregadas y errores observados; no explica causalmente una predicción individual. El notebook de entrenamiento incluye una matriz de confusión y revisión visual de predicciones incorrectas. La auditoría de subgrupos calcula accuracy y F1 macro por características visuales y por clase real.

Aunque `grad-cam` aparece en `requirements.txt`, no se encontró en los notebooks una ejecución guardada de Grad-CAM ni mapas de saliencia. Por tanto, este proyecto no cuenta actualmente con explicaciones visuales de las regiones de la imagen que influyen en una predicción.

## Auditoría por características visuales

En [`eval/auditoria_subgrupos.ipynb`](../eval/auditoria_subgrupos.ipynb), brillo, contraste y colorido se calculan a partir de los píxeles y se dividen en grupos bajo/alto usando la mediana de la muestra. Cada grupo visual contiene 192 imágenes del conjunto de evaluación registrado.

Resultados para EfficientNetB0:

| Atributo | Grupo bajo: accuracy | Grupo alto: accuracy | Diferencia absoluta |
|---|---:|---:|---:|
| Brillo | 85.94% | 83.85% | 2.08 puntos porcentuales |
| Contraste | 85.42% | 84.38% | 1.04 puntos porcentuales |
| Colorido | 83.33% | 86.46% | 3.13 puntos porcentuales |

Estos atributos son proxies visuales simples, no grupos demográficos ni mediciones directas de las condiciones reales de uso. La auditoría no demuestra equidad general ni causalidad; su resultado depende de la muestra y de cómo se definieron los atributos.

## Accuracy por clase real

El mismo notebook informa los siguientes resultados para EfficientNetB0:

| Clase | Imágenes | Accuracy |
|---|---:|---:|
| cardboard | 61 | 96.72% |
| glass | 76 | 81.58% |
| metal | 62 | 87.10% |
| paper | 90 | 81.11% |
| plastic | 73 | 79.45% |
| trash | 22 | 90.91% |

El tamaño de muestra de `trash` es pequeño, así que su porcentaje es especialmente sensible a unos pocos errores. La accuracy agregada de prueba (84.90%) no describe por sí sola el rendimiento por clase. No se encontró una tabla consolidada de precisión, recall y F1 por clase para este modelo.

## Artefactos para revisar

- [Notebook de auditoría de subgrupos](../eval/auditoria_subgrupos.ipynb): cálculo de proxies, métricas y visualización.
- [Notebook de entrenamiento](../notebooks/02_entrenamiento.ipynb): matriz de confusión y análisis de ejemplos.
- [Model card](../MODEL_CARD.md): uso previsto, métricas y limitaciones.

## Interpretación responsable

Una matriz de confusión muestra qué clases se confunden, pero no la causa de cada error. Las diferencias entre subgrupos pueden reflejar composición de la muestra, fondo, encuadre, iluminación u otros factores; no se deben presentar como una explicación causal.

Antes de usar el modelo en una aplicación con consecuencias, revisa manualmente errores representativos y valida con imágenes del contexto real. Si se agregan mapas Grad-CAM u otras explicaciones locales, deben tratarse como aproximaciones del modelo y comprobarse; no son prueba de que el modelo use una característica de forma causal.