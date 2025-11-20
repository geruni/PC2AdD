# src/auto_label_politicos.py

import os
import pandas as pd

from config.settings import SEGMENTS_RAW_DIR, SEGMENTS_LABELED_DIR, URLS_FILE


def _ensure_dirs():
    os.makedirs(SEGMENTS_LABELED_DIR, exist_ok=True)


def _cargar_mapa_videos():
    """
    Lee urls_videos.csv y construye un diccionario:
        id_video -> clase_principal
    """
    df = pd.read_csv(URLS_FILE)

    mapa = {}
    for _, row in df.iterrows():
        vid = str(row["id_video"]).strip()
        clase = str(row["clase_principal"]).strip()
        mapa[vid] = clase

    return mapa


def auto_label_politicos():
    """
    Recorre todos los segmentos en SEGMENTS_RAW_DIR.
    Para cada archivo:
      - Obtiene el id_video (ej. 'vid003' de 'vid003_0123.wav')
      - Consulta su clase_principal en urls_videos.csv
      - Si clase_principal comienza con 'politico', renombra el archivo
        a '<base>_politicoX.wav' y lo mueve a SEGMENTS_LABELED_DIR.

    No toca segmentos cuyo video tenga clase_principal 'ninguno' o 'noesvoz'.
    """
    _ensure_dirs()

    mapa_videos = _cargar_mapa_videos()
    total = 0
    movidos = 0
    sin_mapa = 0
    no_politico = 0

    files = sorted(os.listdir(SEGMENTS_RAW_DIR))

    print("[INFO] Iniciando auto-etiquetado de segmentos 'politicoX'...")
    print(f"[INFO] Segmentos detectados en {SEGMENTS_RAW_DIR}: {len(files)}")

    for fname in files:
        if not fname.endswith(".wav"):
            continue

        total += 1

        base = fname[:-4]  # quitar .wav
        partes = base.split("_")
        if len(partes) < 2:
            print(f"[WARN] Nombre inesperado, se omite: {fname}")
            continue

        id_video = partes[0]  # ej. 'vid003'

        if id_video not in mapa_videos:
            sin_mapa += 1
            continue

        clase = mapa_videos[id_video]

        # Solo heredamos si la clase principal es de tipo 'politicoX'
        if not clase.startswith("politico"):
            no_politico += 1
            continue

        old_path = os.path.join(SEGMENTS_RAW_DIR, fname)
        new_name = f"{base}_{clase}.wav"   # ej. vid003_0123_politico2.wav
        new_path = os.path.join(SEGMENTS_LABELED_DIR, new_name)

        os.rename(old_path, new_path)
        movidos += 1

    print(f"[INFO] Total de segmentos revisados: {total}")
    print(f"[INFO] Segmentos auto-etiquetados como 'politicoX': {movidos}")
    print(f"[INFO] Segmentos cuyo id_video no está en urls_videos.csv: {sin_mapa}")
    print(f"[INFO] Segmentos que pertenecen a videos no 'politicoX' (ninguno/noesvoz): {no_politico}")
