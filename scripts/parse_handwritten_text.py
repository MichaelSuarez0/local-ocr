import easyocr
import torch
from PIL import Image
from transformers import TrOCRProcessor, VisionEncoderDecoderModel

from paddle_pipeline import resolve_device


def ocr_mixed_spanish(image_path, use_gpu=None, confidence_threshold=0.5):
    """
    Mixed document OCR optimized for Spanish
    """
    if use_gpu is None:
        use_gpu = resolve_device() == "gpu" and torch.cuda.is_available()
    device = "cuda" if use_gpu and torch.cuda.is_available() else "cpu"

    # EasyOCR with Spanish
    reader = easyocr.Reader(["es"], gpu=device == "cuda")

    # TrOCR base (better for Spanish than large)
    processor = TrOCRProcessor.from_pretrained("microsoft/trocr-base-handwritten")
    model = VisionEncoderDecoderModel.from_pretrained(
        "microsoft/trocr-base-handwritten"
    )
    model.to(device)

    detections = reader.readtext(image_path)
    full_image = Image.open(image_path).convert("RGB")

    results = []

    for bbox, text, conf in detections:
        x_coords = [p[0] for p in bbox]
        y_coords = [p[1] for p in bbox]
        x_min, x_max = int(min(x_coords)), int(max(x_coords))
        y_min, y_max = int(min(y_coords)), int(max(y_coords))

        cropped = full_image.crop((x_min, y_min, x_max, y_max))

        if conf < confidence_threshold:  # Likely handwritten
            pixel_values = processor(cropped, return_tensors="pt").pixel_values.to(
                device
            )
            generated_ids = model.generate(pixel_values, max_new_tokens=100)
            final_text = processor.batch_decode(
                generated_ids, skip_special_tokens=True
            )[0]
            source = "TrOCR"
        else:
            final_text = text
            source = "EasyOCR"

        results.append({"text": final_text, "confidence": conf, "source": source})

    return results


# Usage
if __name__ == "__main__":
    results = ocr_mixed_spanish("imgs/datanilo.png")

    for i, result in enumerate(results, 1):
        print(f"{i}. {result['text']} [{result['source']}]")
