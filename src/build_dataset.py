# src/build_dataset.py

import os
import pandas as pd
import librosa

from config.settings import SEGMENTS_LABELED_DIR, FEATURES_DATASET, SR_TARGET
from src.extract_features import compute_features_from_array


def parse_label_from_filename(fname: str) -> str:
    """
    Extrae la etiqueta desde el nombre del archivo.
    Ejemplos:
        'vid001_0001_politico1.wav' -> 'politico1'
        'vid003_0010_ninguno.wav'   -> 'ninguno'
    """
    base = os.path.splitext(fname)[0]  # vid001_0001_politico1
    parts = base.split("_")
    return parts[-1]   # asumimos que la última parte es la etiqueta


def build_features_dataset():
    """
    Recorre todos los archivos WAV etiquetados en SEGMENTS_LABELED_DIR,
    calcula las características y construye un CSV en FEATURES_DATASET.
    """
    rows = []

    if not os.path.isdir(SEGMENTS_LABELED_DIR):
        print(f"[ERROR] Directorio no encontrado: {SEGMENTS_LABELED_DIR}")
        return

    files = sorted(os.listdir(SEGMENTS_LABELED_DIR))
    if not files:
        print(f"[WARN] No se encontraron archivos en {SEGMENTS_LABELED_DIR}")
        return

    print("[INFO] Construyendo dataset de características...")

    for fname in files:
        if not fname.endswith(".wav"):
            continue

        file_path = os.path.join(SEGMENTS_LABELED_DIR, fname)
        if not os.path.isfile(file_path):
            continue

        try:
            audio, sr = librosa.load(file_path, sr=SR_TARGET)
        except Exception as e:
            print(f"[ERROR] No se pudo leer {file_path}: {e}")
            continue

        feats = compute_features_from_array(audio)
        label = parse_label_from_filename(fname)

        row = {"id": fname}
        row.update(feats)
        row["clase"] = label

        rows.append(row)

    if not rows:
        print("[WARN] No se generaron filas de datos.")
        return

    df = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(FEATURES_DATASET), exist_ok=True)
    df.to_csv(FEATURES_DATASET, index=False)

    print(f"[OK] Dataset guardado en: {FEATURES_DATASET}")
