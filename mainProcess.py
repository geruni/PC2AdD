# mainProcess.py
# Pipeline completo para la práctica 2
# Incluye: descarga, conversión, segmentación, etiquetado automático y manual,
# y construcción del dataset final de características.

import argparse

# === IMPORTAR TODAS LAS ETAPAS DEL PIPELINE ===
from src.download_audios import download_all_audios
from src.convert_to_wav import convert_all_to_wav
from src.segment_audio import segment_all_files
from src.build_dataset import build_features_dataset
from src.labeling_helper import interactive_labeling

from src.auto_label_noesvoz import auto_label_noesvoz
from src.auto_label_ninguno import auto_label_ninguno
from src.auto_label_politicos import auto_label_politicos
from src.auto_label_por_video import auto_label_por_video



def main():
    parser = argparse.ArgumentParser(description="Pipeline Práctica 2: Dataset de Audio Etiquetado")

    parser.add_argument(
        "--step",
        type=str,
        default="all",
        choices=[
            "download",
            "convert",
            "segment",
            "auto_noesvoz",
            "auto_ninguno",
            "auto_politicos",
            "auto_video",
            "label",
            "features",
            "all",
        ],
    )

    args = parser.parse_args()

    print(f"[INFO] Ejecutando etapa: {args.step}")

    # ==========================================
    #  1. DESCARGA DE VIDEOS
    # ==========================================
    if args.step in ("download", "all"):
        print("\n===== DESCARGA DE AUDIOS =====")
        download_all_audios()

    # ==========================================
    #  2. CONVERTIR A WAV
    # ==========================================
    if args.step in ("convert", "all"):
        print("\n===== CONVERSIÓN A WAV =====")
        convert_all_to_wav()

    # ==========================================
    #  3. SEGMENTACIÓN
    # ==========================================
    if args.step in ("segment", "all"):
        print("\n===== SEGMENTACIÓN =====")
        segment_all_files()

    # ==========================================
    #  4. AUTO-ETIQUETAR NOESVOZ
    # ==========================================
    if args.step == "auto_noesvoz":
        print("\n===== AUTO-ETIQUETADO: noesvoz =====")
        auto_label_noesvoz()

    # ==========================================
    #  5. AUTO-ETIQUETAR NINGUNO (SEGÚN LISTA MANUAL)
    # ==========================================
    if args.step == "auto_ninguno":
        print("\n===== AUTO-ETIQUETADO: ninguno =====")
        auto_label_ninguno()

    # ==========================================
    #  6. AUTO-ETIQUETAR POLITICOX (HERENCIA)
    # ==========================================
    if args.step == "auto_politicos":
        print("\n===== AUTO-ETIQUETADO: politicoX =====")
        auto_label_politicos()

    # ==========================================
    #  7. ETIQUETADO MANUAL (SOLO RESTO)
    # ==========================================
    if args.step == "label":
        print("\n===== ETIQUETADO MANUAL =====")

        etiquetas = [
            "politico1",
            "politico2",
            "politico3",
            "politico4",
            "ninguno",
            "noesvoz",
        ]

        interactive_labeling(etiquetas)
    if args.step == "auto_video":
        auto_label_por_video()

    # ==========================================
    #  8. EXTRAER CARACTERÍSTICAS Y GENERAR DATASET
    # ==========================================
    if args.step in ("features", "all"):
        print("\n===== CONSTRUCCIÓN DEL DATASET =====")
        build_features_dataset()


if __name__ == "__main__":
    main()
