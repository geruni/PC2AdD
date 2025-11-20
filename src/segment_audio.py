# src/segment_audio.py

import os
import math
import librosa
import soundfile as sf

from config.settings import (
    WAV_DIR,
    SEGMENTS_RAW_DIR,
    SEGMENT_DURATION_SEC,
    SR_TARGET,
    OVERLAP_PERCENT,
)


def _ensure_dirs():
    os.makedirs(SEGMENTS_RAW_DIR, exist_ok=True)


def segment_single_file(wav_path: str, out_dir: str):
    """
    Segmenta un archivo WAV en ventanas de tamaño SEGMENT_DURATION_SEC,
    con solapamiento relativo OVERLAP_PERCENT.
    Guarda cada segmento como un nuevo archivo WAV.
    """
    audio, sr = librosa.load(wav_path, sr=SR_TARGET)
    total_samples = len(audio)

    segment_samples = int(SEGMENT_DURATION_SEC * sr)
    step_samples = int(segment_samples * (1.0 - OVERLAP_PERCENT))

    if total_samples < segment_samples:
        print(f"[WARN] Archivo demasiado corto para segmentar: {wav_path}")
        return

    num_segments = math.floor((total_samples - segment_samples) / step_samples) + 1

    base_name = os.path.splitext(os.path.basename(wav_path))[0]

    for i in range(num_segments):
        start = i * step_samples
        end = start + segment_samples
        segment = audio[start:end]

        seg_name = f"{base_name}_{i+1:04d}.wav"
        out_path = os.path.join(out_dir, seg_name)

        sf.write(out_path, segment, sr)

    print(f"[INFO] {wav_path}: {num_segments} segmentos generados.")


def segment_all_files():
    """
    Segmenta todos los archivos WAV en WAV_DIR y coloca los segmentos en SEGMENTS_RAW_DIR.
    """
    _ensure_dirs()

    for fname in os.listdir(WAV_DIR):
        if not fname.endswith(".wav"):
            continue
        wav_path = os.path.join(WAV_DIR, fname)
        if not os.path.isfile(wav_path):
            continue

        segment_single_file(wav_path, SEGMENTS_RAW_DIR)
