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
        return None

    img = Image.fromarray(img).convert("RGB").resize((224, 224))

    # Si model.summary() muestra una capa Rescaling al inicio,
    # deja esta línea así (sin dividir entre 255).
    # Si NO la tiene, usa: np.array(img, dtype=np.float32) / 255.0
    x = np.expand_dims(np.array(img, dtype=np.float32), axis=0)

    preds = model.predict(x, verbose=0)[0]

    return {cls: float(p) for cls, p in zip(CLASSES, preds)}


with gr.Blocks(title="Clasificador de Basura") as demo:
    gr.Markdown("# ♻️ Clasificador de Basura\nEntrenado con TrashNet.")

    with gr.Tab("Cámara en tiempo real"):
        cam = gr.Image(
            sources=["webcam"],
            streaming=True,
            type="numpy",
            label="Cámara"
        )
        out_cam = gr.Label(num_top_classes=3, label="Predicción")
        cam.stream(
            classify,
            inputs=cam,
            outputs=out_cam,
            stream_every=0.5,
            time_limit=120
        )

    with gr.Tab("Subir imagen"):
        up = gr.Image(
            sources=["upload"],
            type="numpy",
            label="Imagen"
        )
        out_up = gr.Label(num_top_classes=3, label="Predicción")
        up.change(classify, inputs=up, outputs=out_up)

demo.launch()