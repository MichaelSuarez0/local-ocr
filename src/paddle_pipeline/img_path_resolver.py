from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).parent.parent
OUTPUT_DIR = ROOT / "output"


@dataclass
class PathConfig:
    root_dir: Path

    def __post_init__(self):
        self.root_dir = Path(self.root_dir)
        for directory in (
            self.input_dir,
            self.raw_output_dir,
            self.clean_output_dir,
        ):
            directory.mkdir(parents=True, exist_ok=True)

    @property
    def output_dir(self):
        return self.root_dir / "output"

    @property
    def input_dir(self):
        return self.root_dir / "input"
    
    @property
    def raw_output_dir(self):
        return self.output_dir / "raw_output"
    
    @property
    def clean_output_dir(self):
        return self.output_dir / "clean_output"

    def txt_path(self, img: Path):
        return self.clean_output_dir / f"{img.name}_ocr.txt"

    def metadata_path(self, img: Path):
        return self.raw_output_dir / f"{img.name}_res.json"


if __name__ == "__main__":
    print(PathConfig(Path("hola")).txt_path)
