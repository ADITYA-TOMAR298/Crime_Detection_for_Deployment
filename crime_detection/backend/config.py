from pathlib import Path
import os
import tempfile
from dotenv import load_dotenv

# Vercel provides production values as process environment variables. Do not
# load a local .env there: it may contain workstation-only database paths.
if not os.getenv("VERCEL"):
    load_dotenv()

ROOT_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = ROOT_DIR / "models"

TRANSFORMER_MODEL = MODEL_DIR / "crime_transformer_v1.pth"

I3D_MODEL = MODEL_DIR / "rgb_imagenet.pt"

# Keep the serverless API lightweight. The worker imports PyTorch only when
# inference is explicitly enabled.
DEVICE = os.getenv("DEVICE", "cpu")

FRAME_SIZE = 224

FEATURE_DIM = 1024

FRAME_SAMPLE_RATE = 5

MIN_SEQUENCE = 8

MAX_SEQUENCE = 32

ALERT_COOLDOWN = 30

# Class Labels
CLASS_NAMES = [
    "Normal",
    "Anomaly"
]

def _camera_source():
    """Return an RTSP URL or device number; unset means no camera is attached."""
    value = os.getenv("CAMERA_SOURCE", "disabled" if os.getenv("VERCEL") else "0").strip()
    if not value or value.lower() in {"none", "disabled"}:
        return None
    return int(value) if value.isdigit() else value


CAMERA_SOURCE = _camera_source()
PIPELINE_ENABLED = os.getenv(
    "PIPELINE_ENABLED",
    "true" if CAMERA_SOURCE is not None else "false",
).lower() == "true"
# Vercel functions have a read-only deployment directory.  Use /tmp there so
# the API can still start; production records and uploads should use the
# managed DATABASE_URL and an object-storage service.
_default_data_dir = Path(tempfile.gettempdir()) / "crime-detection-data" if os.getenv("VERCEL") else ROOT_DIR / "data"
DATA_DIR = Path(os.getenv("DATA_DIR", _default_data_dir))
DATA_DIR.mkdir(parents=True, exist_ok=True)
SNAPSHOT_DIR = DATA_DIR / "snapshots"
PHOTO_DIR = DATA_DIR / "criminal_photos"
SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)
PHOTO_DIR.mkdir(parents=True, exist_ok=True)

CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720

DISPLAY_WIDTH = 1280
DISPLAY_HEIGHT = 720

QUEUE_SIZE = 64

SHOW_FPS = True
SHOW_TIMESTAMP = True
SHOW_STATUS = True
SHOW_CONFIDENCE = True

MODEL_INPUT_SIZE = 224
