from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).parent.parent
OUTPUT_DIR = ROOT / "output"


@dataclass
class ImgPathResolver:
    img_path: Path | str

    def __post_init__(self):
        self._resolve_dirs()

    def _resolve_dirs(self):
        self.img_path = Path(self.img_path)
        self.root_dir = self.img_path.parent.parent
        self.output_dir = self.root_dir / "output"
        self.input_dir = self.root_dir / "input"
        self.raw_output_dir = self.output_dir / "raw_output"
        self.clean_output_dir = self.output_dir / "clean_output"

        for directory in (
            self.input_dir,
            self.raw_output_dir,
            self.clean_output_dir,
        ):
            directory.mkdir(parents=True, exist_ok=True)

    @property
    def txt_path(self):
        return self.clean_output_dir / f"{self.img_path.stem}_ocr.txt"

    @property
    def metadata_path(self):
        return self.raw_output_dir / f"{self.img_path.stem}_res.json"


if __name__ == "__main__":
    print(ImgPathResolver(Path("hola")).txt_path)
