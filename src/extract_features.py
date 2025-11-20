# src/extract_features.py

import numpy as np
import librosa
from scipy.stats import kurtosis, skew


def zero_crossing_rate(x: np.ndarray) -> float:
    """
    Calcula la tasa de cruces por cero promedio del vector de audio.
    """
    zcr = librosa.feature.zero_crossing_rate(x, center=False)
    return float(zcr.mean())


def rms_value(x: np.ndarray) -> float:
    """
    Calcula el valor RMS (root mean square) del vector de audio.
    """
    return float(np.sqrt(np.mean(x ** 2)))


def compute_features_from_array(x: np.ndarray) -> dict:
    """
    Calcula los estadísticos requeridos sobre un array de audio x.
    Retorna un diccionario {nombre_atributo: valor}.
    """
    x = x.astype(np.float64)

    # Básicos
    mean = float(np.mean(x))
    mean_abs = float(np.mean(np.abs(x)))
    median = float(np.median(x))
    median_abs = float(np.median(np.abs(x)))
    std = float(np.std(x))

    # Var = std / mean (cuidando división entre cero)
    var_ratio = float(std / mean) if mean != 0 else 0.0

    # Kurtosis y skewness (colas y asimetría)
    kurt = float(kurtosis(x, fisher=True, bias=False))
    skewness = float(skew(x, bias=False))

    # Cruces por cero
    zcr = zero_crossing_rate(x)

    # Percentiles 0, 10, ..., 100
    percentiles_values = np.percentile(x, [p * 100 for p in np.linspace(0.0, 1.0, 11)])
    percentiles_values = percentiles_values.astype(float)

    # RMS
    rms = rms_value(x)

    feats = {
        "mean": mean,
        "mean_abs": mean_abs,
        "median": median,
        "median_abs": median_abs,
        "std": std,
        "var_ratio": var_ratio,
        "kurtosis": kurt,
        "skewness": skewness,
        "zero_crossing_rate": zcr,
        "rms": rms,
    }

    for i, p in enumerate(np.linspace(0.0, 1.0, 11)):
        key = f"percentile_{int(p * 100):03d}"
        feats[key] = percentiles_values[i]

    return feats
