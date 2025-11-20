# src/download_audios.py

import os
import pandas as pd
from yt_dlp import YoutubeDL

from config.settings import RAW_WEBM_DIR, URLS_FILE


def _ensure_dirs():
    os.makedirs(RAW_WEBM_DIR, exist_ok=True)


def _download_single_audio(video_id: str, url: str) -> str:
    """
    Descarga el audio de un video de YouTube usando yt-dlp.
    Devuelve la ruta final del archivo descargado.
    """

    # Nombre base: vid001, vid002, etc.
    outtmpl = os.path.join(RAW_WEBM_DIR, f"{video_id}.%(ext)s")

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": outtmpl,
        "noplaylist": True,
        # para evitar demasiada salida por consola, puedes controlar 'quiet' o 'verbose'
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        # La extensión real puede ser webm, m4a, etc.
        ext = info.get("ext", "webm")
        downloaded_path = os.path.join(RAW_WEBM_DIR, f"{video_id}.{ext}")
        return downloaded_path


def download_all_audios():
    """
    Lee el CSV de URLs y descarga todos los audios, uno por cada fila.
    """
    _ensure_dirs()

    df = pd.read_csv(URLS_FILE)

    for _, row in df.iterrows():
        video_id = str(row["id_video"])
        url = str(row["url"])

        print(f"[INFO] Descargando {video_id} desde {url} ...")
        try:
            path = _download_single_audio(video_id, url)
            print(f"[OK] Audio descargado en: {path}")
        except Exception as e:
            print(f"[ERROR] No se pudo descargar {video_id}: {e}")
