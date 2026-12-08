from collections.abc import Callable, Iterable, Sequence
from pathlib import Path

from paddle_pipeline.text_pipeline import TextPipeline, apply_text_pipelines


def join_texts(
    paths: Iterable[Path],
    output: Path,
    *,
    separator: str = "\n\n",
    header: Callable[[Path], str] | None = None,
    text_pipelines: Sequence[TextPipeline] = (),
) -> Path:
    """Junta el contenido de varios .txt en un unico archivo.

    Generico: no sabe de examenes ni de nombres concretos.

    - `separator`: texto entre archivos.
    - `header`: funcion que recibe el path y devuelve un encabezado opcional.
    - `text_pipelines`: se aplican al texto de cada archivo antes de unirlo.
    - Sobrescribe `output`, asi que correrlo dos veces no duplica contenido.
    """
    output = Path(output)
    blocks: list[str] = []
    for path in paths:
        path = Path(path)
        if path == output:
            continue
        text = apply_text_pipelines(path.read_text(encoding="utf-8"), text_pipelines)
        text = text.strip()
        if not text:
            continue
        blocks.append(f"{header(path)}\n{text}" if header else text)

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(separator.join(blocks), encoding="utf-8")
    return output


def append_text(output: Path, text: str, *, separator: str = "\n\n") -> Path:
    """Agrega texto al final de un archivo, creandolo si no existe."""
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    text = text.strip()
    if not text:
        return output

    if not output.exists() or not output.read_text(encoding="utf-8").strip():
        output.write_text(text, encoding="utf-8")
        return output

    with output.open("a", encoding="utf-8") as file:
        file.write(f"{separator}{text}")
    return output
