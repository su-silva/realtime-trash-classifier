# Model card: Clasificador de residuos EfficientNetB0

## Resumen

- **Tarea:** clasificación de imágenes en seis categorías de residuos.
- **Arquitectura:** EfficientNetB0 con pesos preentrenados en ImageNet y una cabeza de clasificación de seis salidas.
- **Checkpoint:** `efficientnet_best.keras`, descargado desde [`yaque1/trashnet-efficientnet`](https://huggingface.co/yaque1/trashnet-efficientnet).
- **Estado:** prototipo experimental; no validado para decisiones operativas o regulatorias.

## Uso previsto

El modelo está pensado para demostraciones educativas y experimentación con clasificación visual de residuos. Acepta una imagen y asigna puntuaciones a las clases; la aplicación puede mostrar las principales predicciones.

No está diseñado para sustituir la inspección humana, determinar la reciclabilidad según las reglas de una localidad, ni controlar maquinaria o sistemas de disposición. No debe usarse como única base para decisiones con consecuencias ambientales, económicas o de seguridad.

## Clases de salida

El orden de clases usado por la aplicación es:

1. `cardboard` — cartón
2. `glass` — vidrio
3. `metal` — metal
4. `paper` — papel
5. `plastic` — plástico
6. `trash` — basura

La etiqueta `trash` representa una clase del dataset y no una determinación normativa de que un objeto no sea reciclable.

## Datos de entrenamiento y evaluación

Se usó [TrashNet](https://huggingface.co/datasets/garythung/trashnet), con 2,527 imágenes:

| Clase | Imágenes |
|---|---:|
| cardboard | 403 |
| glass | 501 |
| metal | 410 |
| paper | 594 |
| plastic | 482 |
| trash | 137 |
| **Total** | **2,527** |

El notebook de exploración registra una partición estratificada con semilla 42:

| Subconjunto | Proporción | Imágenes |
|---|---:|---:|
| Entrenamiento | 70% | 1,766 |
| Validación | 15% | 377 |
| Prueba | 15% | 384 |

El conjunto está desbalanceado, en particular entre `paper` (594 imágenes) y `trash` (137). Se usaron pesos de clase en el entrenamiento. Para más contexto sobre el origen, composición y limitaciones de los datos, consulta el [datasheet](docs/datasheet.md).

## Arquitectura y entrenamiento

Las imágenes se redimensionan a 224 × 224 píxeles. La arquitectura documentada en el notebook es:

1. Entrada RGB y capa `Rescaling(255.0)`.
2. EfficientNetB0 sin la capa de clasificación original, inicializada con pesos de ImageNet.
3. `GlobalAveragePooling2D`.
4. `Dropout(0.3)`.
5. Capa densa de seis unidades con `softmax`.

El entrenamiento congela inicialmente la base preentrenada y luego ajusta sus últimas 30 capas. Se usa entropía cruzada categórica y Adam, con tasa de aprendizaje `1e-3` en la primera fase y `1e-5` durante el ajuste fino. El notebook configura parada temprana y reducción de tasa de aprendizaje según la pérdida de validación.

## Preprocesamiento e inferencia

En el pipeline de entrenamiento, las imágenes se escalan a `[0, 1]` antes de entrar al modelo; la capa explícita `Rescaling(255.0)` revierte esa escala antes del preprocesamiento propio de EfficientNet. Para reproducir la evaluación, utiliza el pipeline de [notebooks/02_entrenamiento.ipynb](notebooks/02_entrenamiento.ipynb).

**Advertencia de despliegue:** la aplicación actual convierte las imágenes a RGB y las redimensiona a 224 × 224, pero las entrega como valores `[0, 255]`. Esto no coincide con la entrada `[0, 1]` documentada para el entrenamiento antes de la capa `Rescaling(255.0)`. Por tanto, las métricas de evaluación de abajo no deben interpretarse como una validación de la inferencia en vivo; hay que alinear y volver a verificar el preprocesamiento antes de confiar en sus predicciones.

## Métricas

Resultados registrados en el notebook de entrenamiento:

| Métrica | Resultado |
|---|---:|
| Accuracy de validación | 86.47% |
| Accuracy de prueba | 84.90% |
| Parámetros | 4,057,257 |

La prueba contiene 384 imágenes. El notebook también compara MobileNetV2: obtuvo 79.95% de accuracy de prueba frente al 84.90% de EfficientNetB0, con menor latencia y menos parámetros en el benchmark registrado.

La evaluación de robustez de [eval/robustez_resultados.csv](eval/robustez_resultados.csv) es un experimento separado: reporta 87.50% de accuracy sin perturbación y 60.16% con ruido de nivel 0.2. No debe mezclarse con la métrica de prueba principal, ya que corresponde a una evaluación distinta.

No se dispone en este repositorio de métricas completas de precisión, recall y F1 por clase; la accuracy global puede ocultar un rendimiento desigual entre categorías.

## Limitaciones y riesgos

- El dataset es pequeño y presenta desbalance de clases; los resultados pueden no generalizar a otros objetos o contextos.
- El fondo, la iluminación, el encuadre, la cámara, el estado del residuo y la presencia de varios objetos pueden afectar las predicciones.
- La etiqueta `trash` no codifica políticas locales de reciclaje ni instrucciones de manejo.
- La discrepancia documentada entre el preprocesamiento de entrenamiento e inferencia puede reducir el desempeño de la demo hasta que se corrija y evalúe.
- El benchmark de latencia depende del hardware y no garantiza funcionamiento en tiempo real en todos los equipos.
- Antes de redistribuir el modelo, los pesos preentrenados o los datos, revisa sus condiciones de uso en las fuentes originales.

## Reproducibilidad y artefactos

- Entrenamiento y evaluación: [notebooks/02_entrenamiento.ipynb](notebooks/02_entrenamiento.ipynb).
- Exploración y partición del dataset: [notebooks/01_exploracion.ipynb](notebooks/01_exploracion.ipynb).
- Datasheet: [docs/datasheet.md](docs/datasheet.md).
- Modelo publicado: [`yaque1/trashnet-efficientnet`](https://huggingface.co/yaque1/trashnet-efficientnet).

## Créditos

TrashNet se obtiene desde [Hugging Face](https://huggingface.co/datasets/garythung/trashnet). EfficientNetB0 y sus pesos preentrenados se proporcionan mediante [Keras Applications](https://keras.io/api/applications/efficientnet/). El entrenamiento y la aplicación usan TensorFlow/Keras; la demo web utiliza Gradio.