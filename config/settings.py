# config/settings.py

DATA_DIR = "data"
RAW_WEBM_DIR = f"{DATA_DIR}/raw_webm"
WAV_DIR = f"{DATA_DIR}/wav"
SEGMENTS_RAW_DIR = f"{DATA_DIR}/segments_raw"
SEGMENTS_LABELED_DIR = f"{DATA_DIR}/segments_labeled"

URLS_FILE = f"{DATA_DIR}/urls_videos.csv"
FEATURES_DATASET = "results/features_dataset.csv"

SEGMENT_DURATION_SEC = 1.0
OVERLAP_PERCENT = 0.0

SR_TARGET = 16000

RMS_THRESHOLD_NO_VOZ = 0.01