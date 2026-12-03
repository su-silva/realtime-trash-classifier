import cv2
from pathlib import Path
import time

CLASES = ["background", "cardboard", "glass", "metal", "paper", "plastic", "trash"]
DATA = Path(__file__).parent.parent / "datos_propios"
for c in CLASES:
    (DATA / c).mkdir(parents=True, exist_ok=True)

cap = None
for i in range(4):
    c = cv2.VideoCapture(i, cv2.CAP_DSHOW)
    if c.isOpened() and c.read()[0]:
        cap = c
        break
if cap is None:
    raise SystemExit("No se pudo abrir la cámara")

print("Teclas: 0=background 1=cardboard 2=glass 3=metal 4=paper 5=plastic 6=trash | q=salir")

while True:
    ok, frame = cap.read()
    if not ok:
        break
    h, w = frame.shape[:2]
    lado = min(h, w)
    y0, x0 = (h - lado) // 2, (w - lado) // 2
    recorte = frame[y0:y0 + lado, x0:x0 + lado]

    vista = frame.copy()
    cv2.rectangle(vista, (x0, y0), (x0 + lado, y0 + lado), (255, 255, 255), 2)
    conteos = {c: len(list((DATA / c).glob("*.jpg"))) for c in CLASES}
    cv2.putText(vista, str(conteos), (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
    cv2.imshow("Captura", vista)

    k = cv2.waitKey(1) & 0xFF
    if k == ord("q"):
        break
    if ord("0") <= k <= ord("6"):
        clase = CLASES[k - ord("0")]
        cv2.imwrite(str(DATA / clase / f"{int(time.time()*1000)}.jpg"), recorte)

cap.release()
cv2.destroyAllWindows()