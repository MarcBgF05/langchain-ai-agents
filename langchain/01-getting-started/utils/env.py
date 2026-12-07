# utils/env.py
import os
from pathlib import Path
from dotenv import load_dotenv

# Walk up to the project root (adjust the number of .parent calls to match your layout)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = PROJECT_ROOT / ".env"

_loaded = False


def load_env(required_keys: tuple[str, ...] = ("GOOGLE_API_KEY", "GEMINI_API_KEY")) -> None:
    """Load .env once and verify that at least one required key is present."""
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