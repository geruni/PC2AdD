# src/labeling_helper.py

import os
from playsound import playsound  # <- para reproducir audio

from config.settings import SEGMENTS_RAW_DIR, SEGMENTS_LABELED_DIR


def _ensure_dirs():
    os.makedirs(SEGMENTS_LABELED_DIR, exist_ok=True)


def interactive_labeling(valid_labels):
    """
    Interfaz interactiva para escuchar y etiquetar segmentos.
    """
    _ensure_dirs()

    files = sorted(os.listdir(SEGMENTS_RAW_DIR))

    print("[INFO] Iniciando etiquetado interactivo.")
    print(f"[INFO] Etiquetas válidas: {valid_labels}")
    print("[INFO] Controles: 's' = saltar, 'q' = salir\n")

    for fname in files:
        if not fname.endswith(".wav"):
            continue

        old_path = os.path.join(SEGMENTS_RAW_DIR, fname)

        print(f"\n==========================================")
        print(f"Archivo: {fname}")
        print("Reproduciendo el audio...\n")

        # ▶️ Reproducir el audio
        try:
            playsound(old_path)
        except Exception as e:
            print(f"[ERROR] No se pudo reproducir: {e}")
            continue

        # Pedir etiqueta
        label = input("Etiqueta: ").strip()

        # Controles
        if label.lower() == "q":
            print("[INFO] Etiquetado interrumpido por el usuario.")
            break
        if label.lower() == "s":
            print("[INFO] Segmento saltado.")
            continue

        # Validación
        if label not in valid_labels:
            print("[WARN] Etiqueta inválida.")
            continue

        # Renombrado
        base = os.path.splitext(fname)[0]
        new_name = f"{base}_{label}.wav"
        new_path = os.path.join(SEGMENTS_LABELED_DIR, new_name)

        os.rename(old_path, new_path)
        print(f"[OK] Guardado como: {new_name}")
