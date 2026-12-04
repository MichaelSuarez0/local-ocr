from config import INPUT_DIR, paddle_pipeline
from paddleocr import PaddleOCR

from paddle_pipeline import ImgPathResolver

IMG_PATHS = list(
    map(
        lambda x: ImgPathResolver(x),
        (filter(lambda x: x.name.startswith("micha"), INPUT_DIR.iterdir())),
    )
)


def apply_ocr():
    ocr = PaddleOCR(
        lang="es",
        use_doc_orientation_classify=True,
        use_doc_unwarping=True,
        use_textline_orientation=True,
        device="gpu",
        text_det_limit_type="max",
        text_det_limit_side_len=2000,
        text_det_thresh=0.5,  # antes 0.3 — más sensible a candidatos débiles
        text_det_box_thresh=0.4,  # antes 0.5 — menos exigente para confirmar una caja
        text_det_unclip_ratio=1,  # antes 1.6 — cajas más generosas, evita cortar texto
    )
    return paddle_pipeline.apply_ocr(ocr, img=IMG_PATHS)


if __name__ == "__main__":
    apply_ocr()
