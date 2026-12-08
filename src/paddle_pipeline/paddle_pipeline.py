import time
import warnings
from collections.abc import Sequence
from pathlib import Path

from paddleocr import PaddleOCR

from paddle_pipeline.img_path_resolver import PathConfig
from paddle_pipeline.text_pipeline import TextPipeline, apply_text_pipelines


class PaddlePipeline:
    def __init__(
        self,
        config: PathConfig,
        threshold_warning: float = 0.9,
        text_pipelines: Sequence[TextPipeline] = (),
    ):
        self.threshold_warning = threshold_warning
        self.config = config
        # Post-procesos opcionales (texto -> texto) que se aplican en orden
        # antes de guardar en clean_output. Ej: [clean_ocr_text].
        self.text_pipelines = list(text_pipelines)

    def postprocess(self, text: str) -> str:
        return apply_text_pipelines(text, self.text_pipelines)

    def apply_ocr(self, ocr: PaddleOCR, img: Path | list[Path]) -> list[str]:
        if not isinstance(img, list):
            img = [img]
        total = len(img)
        print(f"Procesando {total} imagen(es)...")
        [print(f" - {str(single_img)}") for single_img in img]

        texts: list[str] = []
        start = time.perf_counter()
        last = start
        # predict() devuelve un generador: se consume a medida que cada imagen termina,
        # asi el progreso se printea imagen por imagen y no al final de todas.
        for index, (res, single_img) in enumerate(
            zip(ocr.predict([str(single_img) for single_img in img]), img), start=1
        ):
            now = time.perf_counter()
            res.print()
            res.save_to_img(str(self.config.raw_output_dir))
            res.save_to_json(str(self.config.raw_output_dir))
            text_parsed = self.postprocess("\n".join(res["rec_texts"]))
            precision_parsed: list[float] = res["rec_scores"]
            if any(
                precision < self.threshold_warning for precision in precision_parsed
            ):
                warnings.warn(
                    f"{single_img.name}: hay precisiones menores a {self.threshold_warning}"
                )
            texts.append(text_parsed)
            txt_path = self.config.txt_path(single_img)
            txt_path.write_text(text_parsed, encoding="utf-8")
            print(
                f"[{index}/{total}] OK {single_img.name} en {now - last:.1f}s"
                f" (acumulado {now - start:.1f}s) -> {txt_path}",
                flush=True,
            )
            last = now

        return texts
