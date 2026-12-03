def classify(img):
    if img is None:
        return None

    img = Image.fromarray(img).convert("RGB").resize((224, 224))
    x = np.expand_dims(np.array(img, dtype=np.float32), axis=0)  # quita /255 si el modelo ya lo hace
    preds = model.predict(x, verbose=0)[0]
    return {cls: float(p) for cls, p in zip(CLASSES, preds)}


with gr.Blocks(title="Clasificador de Basura") as demo:
    gr.Markdown("# ♻️ Clasificador de Basura\nEntrenado con TrashNet.")

    with gr.Tab("Cámara en tiempo real"):
        cam = gr.Image(sources=["webcam"], streaming=True, type="numpy", label="Cámara")
        out_cam = gr.Label(num_top_classes=3, label="Predicción")
        cam.stream(classify, inputs=cam, outputs=out_cam,
                   stream_every=0.5, time_limit=120)

    with gr.Tab("Subir imagen"):
        up = gr.Image(sources=["upload"], type="numpy", label="Imagen")
        out_up = gr.Label(num_top_classes=3, label="Predicción")
        up.change(classify, inputs=up, outputs=out_up)

demo.launch()