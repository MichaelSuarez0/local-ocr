import warnings

from paddleocr import PaddleOCR

from paddle_pipeline.img_path_resolver import ImgPathResolver


class PaddlePipeline:
    def __init__(self, threshold_warning: float = 0.9):
        self.threshold_warning = threshold_warning

    def apply_ocr(
        self, ocr: PaddleOCR, img: ImgPathResolver | list[ImgPathResolver]
    ) -> list[str]:
        if not isinstance(img, list):
            img = [img]
        [print(f" - {str(single_img.img_path)}") for single_img in img]
        result = ocr.predict(list(str(single_img.img_path) for single_img in img))

        texts: list[str] = []
        for res, single_img in zip(result, img):
            res.print()
            res.save_to_img(str(single_img.raw_output_dir))
            res.save_to_json(str(single_img.raw_output_dir))
            text_parsed = "\n".join(res["rec_texts"])
            precision_parsed: list[float] = res["rec_scores"]
            if any(
                precision < self.threshold_warning for precision in precision_parsed
            ):
                warnings.warn(f"Hay precisiones menores a {self.threshold_warning}")
            texts.append(text_parsed)
            print(f"Saving {single_img.txt_path}")
            single_img.txt_path.write_text(text_parsed, encoding="utf-8")

        return texts
