# utils/env.py
import os
from pathlib import Path
from dotenv import load_dotenv

# Sube hasta la raíz del proyecto (ajusta el número de .parent según tu estructura)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = PROJECT_ROOT / ".env"

_loaded = False


def load_env(required_keys: tuple[str, ...] = ("GOOGLE_API_KEY", "GEMINI_API_KEY")) -> None:
    """Carga el .env una sola vez y valida que exista al menos una de las keys requeridas."""
    global _loaded
    if _loaded:
        return

    load_dotenv(dotenv_path=ENV_PATH)

    if not any(os.getenv(k) for k in required_keys):
        raise RuntimeError(
            f"Missing one of: {', '.join(required_keys)}. "
            f"Revisa que exista {ENV_PATH}"
        )

    _loaded = True