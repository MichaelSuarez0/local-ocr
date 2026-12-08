from pathlib import Path

from paddle_pipeline import PaddlePipeline, PathConfig, clean_ocr_text

ROOT = Path(__file__).parent.parent
OUTPUT_DIR = ROOT / "output"
INPUT_DIR = ROOT / "input"

path_config = PathConfig(root_dir=ROOT)

paddle_pipeline = PaddlePipeline(path_config, text_pipelines=[clean_ocr_text])

if __name__ == "__main__":
    for path in INPUT_DIR.rglob("*_ocr.txt"):
        path.unlink()
