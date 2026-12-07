"""Punto de entrada con selector gráfico de archivos."""

import os
from tkinter import Tk, filedialog

from config import load_config
from transcription import MEDIA_EXTENSIONS, transcribe_media
from workflow import create_workflow


def display_results(result: dict, meeting_num: int = 1) -> None:
    print(f"\n📋 RESULTADOS - REUNIÓN #{meeting_num}")
    print(f"\n👥 Participantes ({len(result['participants'])}):")
    for item in result["participants"]:
        print(f"   • {item}")
    print(f"\n📍 Temas tratados ({len(result['topics'])}):")
    for item in result["topics"]:
        print(f"   • {item}")
    print(f"\n✅ Acciones acordadas ({len(result['action_items'])}):")
    for item in result["action_items"] or ["No se definieron acciones específicas"]:
        print(f"   • {item}")
    print("\n📄 MINUTA FORMAL:\n" + result["minutes"])
    print("\n💡 RESUMEN EJECUTIVO:\n" + result["summary"])


def main() -> None:
    load_config()
    app = create_workflow()
    root = Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(
        title="Selecciona un vídeo, audio o transcripción",
        filetypes=[("Vídeo/Audio", "*.mp4 *.mov *.m4a *.mp3 *.wav *.mkv *.webm"), ("Texto", "*.txt *.md")],
    )
    root.destroy()
    if not file_path:
        print("No se seleccionó archivo.")
        return

    if os.path.getsize(file_path) == 0:
        raise ValueError("El archivo seleccionado está vacío")
    extension = os.path.splitext(file_path)[1].lower()
    if extension in MEDIA_EXTENSIONS:
        notes = transcribe_media(file_path)
    elif extension in {".txt", ".md"}:
        with open(file_path, encoding="utf-8", errors="ignore") as source:
            notes = source.read()
    else:
        raise ValueError(f"Extensión no soportada: {extension}")
    if not notes.strip():
        raise ValueError("No se obtuvieron notas para procesar")
    display_results(app.invoke({"notes": notes, "participants": [], "topics": [], "action_items": [], "minutes": "", "summary": ""}))


if __name__ == "__main__":
    main()
