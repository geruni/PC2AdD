# src/auto_label_noesvoz.py

import os
import librosa
import numpy as np

from config.settings import (
    SEGMENTS_RAW_DIR,
    SEGMENTS_LABELED_DIR,
    SR_TARGET,
    RMS_THRESHOLD_NO_VOZ,
)


def _ensure_dirs():
    os.makedirs(SEGMENTS_LABELED_DIR, exist_ok=True)


def _es_no_voz(audio: np.ndarray, umbral_rms: float) -> bool:
    """
    Decide si un segmento no contiene voz de persona
    usando un criterio simple de energía (RMS).
    """
    audio = audio.astype(np.float64)
    rms = float(np.sqrt(np.mean(audio ** 2)))

    return rms < umbral_rms


def auto_label_noesvoz():
    """
    Recorre todos los segmentos en SEGMENTS_RAW_DIR, calcula su RMS,
    y si está por debajo de RMS_THRESHOLD_NO_VOZ, los etiqueta como 'noesvoz'
    (renombrando y moviendo a SEGMENTS_LABELED_DIR).

    El resto de segmentos se dejan sin tocar, para etiquetado manual.
    """
    _ensure_dirs()

    if not os.path.isdir(SEGMENTS_RAW_DIR):
        print(f"[ERROR] Directorio no encontrado: {SEGMENTS_RAW_DIR}")
        return

    files = sorted(os.listdir(SEGMENTS_RAW_DIR))

    total = 0
    marcados_no_voz = 0

    print("[INFO] Inicio de etiquetado automático de 'noesvoz'...")
    print(f"[INFO] Umbral RMS = {RMS_THRESHOLD_NO_VOZ}")

    for fname in files:
        if not fname.endswith(".wav"):
            continue

        old_path = os.path.join(SEGMENTS_RAW_DIR, fname)
        if not os.path.isfile(old_path):
            continue

        total += 1

        try:
            audio, sr = librosa.load(old_path, sr=SR_TARGET)
        except Exception as e:
            print(f"[WARN] No se pudo leer {old_path}: {e}")
            continue

        if _es_no_voz(audio, RMS_THRESHOLD_NO_VOZ):
            base = os.path.splitext(fname)[0]  # p.ej. vid001_0001
            new_name = f"{base}_noesvoz.wav"
            new_path = os.path.join(SEGMENTS_LABELED_DIR, new_name)

            os.rename(old_path, new_path)
            marcados_no_voz += 1

    print(f"[INFO] Segmentos inspeccionados: {total}")
    print(f"[INFO] Segmentos marcados como 'noesvoz': {marcados_no_voz}")
    print(f"[INFO] Segmentos restantes para etiquetado manual: {total - marcados_no_voz}")
