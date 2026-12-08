"""
Este script convierte una serie de capturas de examen en Paideia a un .txt
"""

from pathlib import Path

from config import INPUT_DIR, OUTPUT_DIR, paddle_pipeline, path_config
from paddleocr import PaddleOCR

from paddle_pipeline import join_texts, resolve_device

EXAMEN_PATH = OUTPUT_DIR / "examen.txt"


def build_examen():
    """Junta todos los txt de clean_output en output/examen.txt."""
    files = sorted(path_config.clean_output_dir.glob("*.txt"))
    print(f"Juntando {len(files)} archivo(s) de {path_config.clean_output_dir}")
    for path in files:
        print(f" - {path.name}")

    output = join_texts(files, EXAMEN_PATH)
    size_kb = output.stat().st_size / 1024
    print(f"examen.txt -> {output} ({size_kb:.1f} KB)")
    return output


IMG_PATHS = list(
    map(
        lambda x: Path(x),
        (filter(lambda x: x.name.startswith("IMG"), INPUT_DIR.iterdir())),
    )
)


def apply_ocr():
    """Aplica OCR específico para capturas de pantalla de un examen"""
    ocr = PaddleOCR(
        # Mobile en vez de PP-OCRv6_medium: el rec v6 tarda ~2 min/imagen en CPU.
        # latin_rec maneja bien ingles + acentos espanoles ("Seleccione una", "Quitar mi eleccion").
        text_detection_model_name="PP-OCRv5_mobile_det",
        text_recognition_model_name="latin_PP-OCRv5_mobile_rec",
        use_doc_orientation_classify=True,
        use_doc_unwarping=False,
        use_textline_orientation=True,
        device=resolve_device(),
        # oneDNN (MKLDNN) + executor PIR falla con PP-OCRv6 en CPU:
        # "ConvertPirAttribute2RuntimeAttribute not support [ArrayAttribute<DoubleAttribute>]"
        enable_mkldnn=True,
        text_det_limit_type="max",
        text_det_limit_side_len=2000,
        text_det_thresh=0.5,  # antes 0.3 — más sensible a candidatos débiles
        text_det_box_thresh=0.4,  # antes 0.5 — menos exigente para confirmar una caja
        text_det_unclip_ratio=1,  # antes 1.6 — cajas más generosas, evita cortar texto
    )
    paddle_pipeline.apply_ocr(ocr, img=IMG_PATHS)

def main():
    apply_ocr()
    build_examen()


if __name__ == "__main__":
    main()
