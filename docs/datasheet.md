# Datasheet: TrashNet

## Identificación y origen

- **Nombre:** TrashNet.
- **Fuente usada por este proyecto:** [garythung/trashnet en Hugging Face](https://huggingface.co/datasets/garythung/trashnet).
- **Formato:** imágenes de objetos de residuos organizadas por directorio según su clase.
- **Tamaño registrado:** 2,527 imágenes.

## Composición

| Clase | Imágenes |
|---|---:|
| cardboard | 403 |
| glass | 501 |
| metal | 410 |
| paper | 594 |
| plastic | 482 |
| trash | 137 |
| **Total** | **2,527** |

Las clases están desbalanceadas: `paper` contiene más imágenes que las demás y `trash` es la clase minoritaria.

## Preparación para este proyecto

Se separaron las imágenes de forma estratificada, con semilla 42, en entrenamiento (70%, 1,766 imágenes), validación (15%, 377) y prueba (15%, 384). La resolución de entrada de los modelos es 224 × 224 píxeles y las etiquetas corresponden a las seis clases indicadas arriba.

## Usos previstos y no previstos

El conjunto se usó para entrenar y evaluar un clasificador experimental de imágenes de residuos. No se debe interpretar la etiqueta `trash` como una decisión normativa sobre reciclabilidad: las reglas dependen del material, el estado del objeto y la localidad. El conjunto tampoco representa necesariamente las condiciones de una cámara web o de todos los contextos reales de recolección.

## Calidad, sesgos y consideraciones

El tamaño reducido y el desbalance pueden afectar la generalización, en especial para la clase minoritaria. Variaciones de iluminación, fondo, encuadre, tipo de objeto y origen geográfico pueden causar errores. Las evaluaciones de este repositorio no demuestran representatividad universal.

## Licencia y atribución

Consulta la ficha y las condiciones de uso en la fuente original antes de copiar o redistribuir los datos. Este repositorio no verifica ni reemplaza la licencia aplicable al dataset upstream.
