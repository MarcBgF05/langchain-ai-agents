"""Transcripción multimedia mediante Gemini Files API."""

import time
from pathlib import Path

from google import genai


MEDIA_EXTENSIONS = {".mp4", ".mov", ".m4a", ".mp3", ".wav", ".mkv", ".webm"}


def transcribe_media(file_path: str) -> str:
    path = Path(file_path)
    if not path.is_file() or path.stat().st_size == 0:
        raise ValueError("El archivo multimedia no existe o está vacío")

    client = genai.Client()
    uploaded = None
    try:
        uploaded = client.files.upload(file=str(path))
        while getattr(uploaded, "state", None) and uploaded.state.name not in {"ACTIVE", "FAILED"}:
            time.sleep(2)
            uploaded = client.files.get(name=uploaded.name)

        if getattr(uploaded, "state", None) and uploaded.state.name == "FAILED":
            raise RuntimeError("Gemini no pudo procesar el archivo multimedia")

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=[
                uploaded,
                "Transcribe palabra por palabra este archivo en español. "
                "Conserva el orden de intervención y etiqueta hablantes si es posible. "
                "Es una reunión de trabajo con múltiples participantes.",
            ],
        )
        if not response.text:
            raise RuntimeError("Gemini devolvió una transcripción vacía")
        return response.text.strip()
    finally:
        if uploaded is not None:
            try:
                client.files.delete(name=uploaded.name)
            except Exception as error:
                print(f"⚠ No se pudo eliminar el archivo remoto: {error}")
