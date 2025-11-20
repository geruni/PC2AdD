# src/convert_to_wav.py

import os
import subprocess

from config.settings import RAW_WEBM_DIR, WAV_DIR, SR_TARGET

# RUTA COMPLETA A FFMPEG EN TU MÁQUINA
FFMPEG_PATH = r"C:\Program Files\ffmpeg-8.0.1-full_build\bin\ffmpeg.exe"


def _ensure_dirs():
    os.makedirs(WAV_DIR, exist_ok=True)


def convert_file_to_wav(input_path: str, output_path: str, sr: int = SR_TARGET):
    """
    Convierte un archivo de audio (webm, m4a, mp4, etc.) a WAV mono,
    con frecuencia de muestreo fija.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    cmd = [
        FFMPEG_PATH,   # usamos la ruta completa, no solo 'ffmpeg'
        "-y",
        "-i", input_path,
        "-ar", str(sr),
        "-ac", "1",
        output_path,
    ]

    print(f"[FFMPEG] {input_path} -> {output_path}")
    subprocess.run(cmd, check=True)


def convert_all_to_wav():
    """
    Recorre todos los archivos en RAW_WEBM_DIR y los convierte a WAV_DIR.
    """
    _ensure_dirs()

    files = os.listdir(RAW_WEBM_DIR)
    print("[INFO] Archivos encontrados en data/raw_webm:", files)

    for fname in files:
        in_path = os.path.join(RAW_WEBM_DIR, fname)
        if not os.path.isfile(in_path):
            continue

        # aceptamos cualquier extensión que haya dejado yt-dlp
        base, _ = os.path.splitext(fname)
        out_path = os.path.join(WAV_DIR, f"{base}.wav")

        try:
            convert_file_to_wav(in_path, out_path)
            print(f"[OK] Convertido: {out_path}")
        except Exception as e:
            print(f"[ERROR] No se pudo convertir {in_path}: {e}")
