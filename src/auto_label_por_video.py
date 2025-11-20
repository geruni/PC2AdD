# src/auto_label_por_video.py

import os
import pandas as pd
from config.settings import SEGMENTS_RAW_DIR, SEGMENTS_LABELED_DIR, URLS_FILE


def _ensure_dirs():
    os.makedirs(SEGMENTS_LABELED_DIR, exist_ok=True)


def auto_label_por_video():
    """
    Etiqueta TODOS los segmentos de un video completo según su clase_principal.
    - Si clase_principal = 'ninguno' --> etiqueta todos los segmentos como ninguno
    - Si clase_principal = 'noesvoz' --> etiqueta todos los segmentos como noesvoz
    - No toca videos politicoX (eso lo hace auto_label_politicos)
    """

    _ensure_dirs()

    df = pd.read_csv(URLS_FILE)
    mapa = {row.id_video: row.clase_principal.strip()
            for _, row in df.iterrows()}

    total = 0
    movidos = 0

    for fname in sorted(os.listdir(SEGMENTS_RAW_DIR)):
        if not fname.endswith(".wav"):
            continue

        total += 1

        base = fname[:-4]          # vid011_0034
        id_video = base.split("_")[0]

        if id_video not in mapa:
            continue

        clase = mapa[id_video]

        # Solo actuamos si NO es politicoX
        if clase.startswith("politico"):
            continue

        # Etiquetar según la clase exacta del video
        old_path = os.path.join(SEGMENTS_RAW_DIR, fname)
        new_name = f"{base}_{clase}.wav"
        new_path = os.path.join(SEGMENTS_LABELED_DIR, new_name)

        os.rename(old_path, new_path)
        movidos += 1

    print(f"[INFO] Segmentos inspeccionados: {total}")
    print(f"[INFO] Segmentos movidos por herencia directa (ninguno/noesvoz): {movidos}")
