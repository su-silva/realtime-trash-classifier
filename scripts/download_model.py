from huggingface_hub import hf_hub_download
from pathlib import Path

DEST = Path(__file__).parent.parent / "models"
DEST.mkdir(exist_ok=True)

path = hf_hub_download(
    repo_id="yaque1/trashnet-efficientnet",
    filename="efficientnet_best.keras",
    local_dir=DEST,
)
print(f"Modelo descargado en: {path}")
