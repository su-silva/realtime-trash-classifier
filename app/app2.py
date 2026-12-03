import cv2
import numpy as np
import tensorflow as tf
from pathlib import Path

CLASSES = ["cardboard", "glass", "metal", "paper", "plastic", "trash"]

MODEL_PATH = Path(__file__).parent.parent / "models" / "efficientnet_best.keras"

# Pon True solo si tu modelo NO tiene capa Rescaling al inicio
NORMALIZE = False

print("Cargando modelo...")
model = tf.keras.models.load_model(MODEL_PATH)
print("Modelo listo.")


def abrir_camara():
    # Prueba varios índices por si hay cámaras virtuales
    for i in range(4):
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
        if cap.isOpened():
            ok, _ = cap.read()
            if ok:
                print(f"Usando cámara índice {i}")
                return cap
        cap.release()
    return None


from collections import deque

HISTORIAL = 10        # frames que se promedian
UMBRAL = 0.60         # debajo de esto muestra "No seguro"

cap = abrir_camara()
if cap is None:
    raise SystemExit("No se pudo abrir ninguna cámara.")

historial = deque(maxlen=HISTORIAL)
frame_count = 0
label, conf = "...", 0.0

while True:
    ok, frame = cap.read()
    if not ok:
        break

    h, w = frame.shape[:2]
    lado = min(h, w)
    y0, x0 = (h - lado) // 2, (w - lado) // 2
    recorte = frame[y0:y0 + lado, x0:x0 + lado]       # cuadrado central

    if frame_count % 3 == 0:
        rgb = cv2.cvtColor(recorte, cv2.COLOR_BGR2RGB)
        rgb = cv2.resize(rgb, (224, 224))
        x = np.expand_dims(rgb.astype(np.float32), axis=0)
        if NORMALIZE:
            x /= 255.0

        preds = model.predict(x, verbose=0)[0]
        historial.append(preds)

        promedio = np.mean(historial, axis=0)
        idx = int(np.argmax(promedio))
        conf = float(promedio[idx])
        label = CLASSES[idx] if conf >= UMBRAL else "No seguro"

    frame_count += 1

    # Dibuja el cuadro de recorte para que sepas dónde poner el objeto
    cv2.rectangle(frame, (x0, y0), (x0 + lado, y0 + lado), (255, 255, 255), 2)
    cv2.rectangle(frame, (0, 0), (420, 45), (0, 0, 0), -1)
    cv2.putText(frame, f"{label}: {conf:.0%}", (10, 32),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Clasificador de basura (q para salir)", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()