import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image
from pathlib import Path

MODEL_PATH = Path(__file__).parent.parent / "models" / "efficientnet_best.keras"
CLASSES = ["cardboard", "glass", "metal", "paper", "plastic", "trash"]

print("Cargando modelo...")
model = tf.keras.models.load_model(MODEL_PATH)
print("Modelo listo.")

def classify(img):
    if img is None:
        return {}
    img = Image.fromarray(img).resize((224, 224))
    x = np.expand_dims(np.array(img) / 255.0, 0)
    preds = model.predict(x, verbose=0)[0]
    return {c: float(p) for c, p in zip(CLASSES, preds)}

demo = gr.Interface(
    fn=classify,
    inputs=gr.Image(sources=["webcam"], type="numpy", label="Camara"),
    outputs=gr.Label(num_top_classes=3, label="Prediccion"),
    live=True,
    title="Clasificador de Basura en Tiempo Real",
)

demo.launch()
