import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image
from pathlib import Path
from huggingface_hub import hf_hub_download
import shutil

CLASSES = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash"
]

MODEL_DIR = Path(__file__).parent.parent / "models"
MODEL_DIR.mkdir(exist_ok=True)

MODEL_PATH = MODEL_DIR / "efficientnet_best.keras"

if not MODEL_PATH.exists():
    print("Descargando modelo desde Hugging Face...")

    downloaded_file = hf_hub_download(
        repo_id="yaque1/trashnet-efficientnet",
        filename="efficientnet_best.keras"
    )

    shutil.copy(downloaded_file, MODEL_PATH)

print("Cargando modelo...")
model = tf.keras.models.load_model(MODEL_PATH)
print("Modelo listo.")


def classify(img):
    if img is None:
        return {"error": "No se recibió ninguna imagen"}

    img = Image.fromarray(img).convert("RGB")
    img = img.resize((224, 224))

    x = np.array(img, dtype=np.float32) / 255.0
    x = np.expand_dims(x, axis=0)

    preds = model.predict(x, verbose=0)[0]

    return {
        cls: float(prob)
        for cls, prob in zip(CLASSES, preds)
    }


demo = gr.Interface(
    fn=classify,
    inputs=gr.Image(
        sources=["upload", "webcam"],
        type="numpy",
        label="Imagen o Cámara"
    ),
    outputs=gr.Label(
        num_top_classes=3,
        label="Predicción"
    ),
    title="Clasificador de Basura",
    description="Clasifica residuos entrenado con TrashNet.",
    live=True
)

demo.launch()