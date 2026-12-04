from pathlib import Path

from paddle_pipeline import PaddlePipeline

ROOT = Path(__file__).parent.parent
OUTPUT_DIR = ROOT / "output"
INPUT_DIR = ROOT / "input"

paddle_pipeline = PaddlePipeline()

if __name__ == "__main__":
    for path in INPUT_DIR.rglob("*_ocr.txt"):
        path.unlink()
