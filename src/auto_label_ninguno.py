# src/auto_label_ninguno.py

import os
from config.settings import SEGMENTS_RAW_DIR, SEGMENTS_LABELED_DIR


def _ensure_dirs():
    os.makedirs(SEGMENTS_LABELED_DIR, exist_ok=True)


def expand_range(prefix, start, end):
    """
    Genera todos los nombres vidXXX_XXXX para un rango.
    """
    return [f"{prefix}_{i:04d}" for i in range(start, end + 1)]


def get_all_ninguno_segments():
    """
    Lista completa proporcionada por el usuario.
    Se devuelve como una lista de strings sin extensión.
    """

    segmentos = []

    # vid001
    segmentos += ["vid001_0471", "vid001_0472"]

    # vid003
    segmentos += ["vid003_0001"]

    # vid004
    segmentos += expand_range("vid004", 1, 6)
    segmentos += expand_range("vid004", 397, 471)

    # vid005
    segmentos += expand_range("vid005", 71, 92)
    segmentos += expand_range("vid005", 125, 156)
    segmentos += expand_range("vid005", 216, 230)
    segmentos += expand_range("vid005", 250, 265)
    segmentos += expand_range("vid005", 290, 320)
    segmentos += expand_range("vid005", 340, 352)
    segmentos += expand_range("vid005", 363, 375)
    segmentos += expand_range("vid005", 383, 402)
    segmentos += expand_range("vid005", 445, 460)
    segmentos += expand_range("vid005", 513, 516)

    # vid008
    segmentos += expand_range("vid008", 44, 56)
    segmentos += expand_range("vid008", 202, 230)
    segmentos += expand_range("vid008", 402, 495)

    # vid010
    segmentos += expand_range("vid010", 1, 33)
    segmentos += expand_range("vid010", 578, 593)

    return set(segmentos)  # evitar duplicados


def auto_label_ninguno():
    _ensure_dirs()

    ningunos = get_all_ninguno_segments()
    total_moved = 0

    for fname in sorted(os.listdir(SEGMENTS_RAW_DIR)):
        if not fname.endswith(".wav"):
            continue

        base = fname.replace(".wav", "")

        if base in ningunos:
            old_path = os.path.join(SEGMENTS_RAW_DIR, fname)
            new_name = f"{base}_ninguno.wav"
            new_path = os.path.join(SEGMENTS_LABELED_DIR, new_name)

            os.rename(old_path, new_path)
            total_moved += 1

    print(f"[INFO] Segmentos etiquetados como 'ninguno': {total_moved}")
