# Costos y recursos

## Alcance

Este documento resume los recursos que aparecen en el repositorio. No hay un registro de horas facturadas, tarifas de servicios, consumo eléctrico ni costos de almacenamiento; por eso no se reporta un total monetario.

## Recursos observados

| Etapa | Recurso documentado | Información de costos disponible |
|---|---|---|
| Entrenamiento | Notebook configurado para Google Colab con GPU T4 | No se guardó la duración facturable ni el tipo de cuenta/tarifa. La mención de T4 en el notebook no basta para calcular un costo. |
| Descarga de datos | TrashNet se descarga desde Hugging Face | No se registraron tráfico ni cargos de transferencia. |
| Descarga del modelo | `efficientnet_best.keras` se obtiene de Hugging Face si no existe localmente | El benchmark del notebook registra un tamaño aproximado de 16.35 MB; no hay cargos de hosting documentados. |
| Inferencia de demo | Gradio y TensorFlow corren en el equipo que inicia la app | No hay un servicio de inferencia alojado ni una tarifa de ejecución configurados en el repositorio. |
| Dependencias | Paquetes listados en `requirements.txt` | El repositorio no registra costos de licencias. Revisa las condiciones de cada paquete antes de redistribuir o desplegar. |

## Benchmark de inferencia

El notebook mide el modelo tras una predicción de calentamiento y luego ejecuta diez predicciones de batches de prueba de 32 imágenes; divide el tiempo total por el número de imágenes:

| Modelo | Latencia reportada | FPS estimados | Tamaño reportado |
|---|---:|---:|---:|
| MobileNetV2 | 3.75 ms/imagen | 266.3 | No se incluye aquí |
| EfficientNetB0 | 5.52 ms/imagen | 181.1 | 16.35 MB |

Estos números son mediciones del benchmark del notebook, no del tiempo completo de respuesta de Gradio o de una cámara en un equipo de usuario. El hardware efectivo y su costo no están incluidos en el artefacto de resultados; no se deben usar como garantía de rendimiento o cotización.

## Cómo estimar un costo para una ejecución

Para un entrenamiento en un servicio de pago, calcula:

```text
costo de entrenamiento =
    horas de GPU × tarifa por hora
    + almacenamiento
    + transferencia de datos
```

Registra la GPU realmente asignada, el tiempo de uso facturable, la región y la tarifa vigente del proveedor. Para uso local, añade el costo de electricidad y del equipo solo si tu caso de negocio lo requiere. Si se aloja la demo en la nube, incluye además hosting, transferencia y almacenamiento persistente; este repositorio no configura ese despliegue.

## Costos que no deben confundirse

- Los tiempos de entrenamiento y las latencias informadas no equivalen a precios monetarios.
- El tamaño del archivo del modelo es una medición de almacenamiento, no un costo de hosting.
- Que un servicio o paquete esté disponible gratuitamente en un contexto no garantiza que siga siendo gratuito ni que sus términos permitan cualquier uso.