import re
import unicodedata

# Lineas de interfaz del examen que no aportan al texto de la pregunta.
NOISE_PREFIXES = (
    "seleccione una",
    "quitar mi eleccion",
)

# Ultima opcion de cada pregunta (a., b., c.): sirve para separar preguntas.
OPTION_C_PATTERN = re.compile(r"^\s*c\s*[.:]")


def _normalize(line: str) -> str:
    """Minusculas y sin tildes, para comparar lineas de ruido del OCR."""
    decomposed = unicodedata.normalize("NFD", line)
    without_accents = "".join(
        char for char in decomposed if unicodedata.category(char) != "Mn"
    )
    return without_accents.strip().lower()


def clean_ocr_text(text: str) -> str:
    """Quita ruido del OCR e inserta una linea en blanco entre preguntas.

    - Elimina lineas que empiezan con "Seleccione una" o "Quitar mi eleccion"
      (sin importar mayusculas/tildes).
    - Agrega una linea en blanco despues de la opcion "c." de cada pregunta.
    """
    lines: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        if not line.strip():
            continue
        if any(_normalize(line).startswith(prefix) for prefix in NOISE_PREFIXES):
            continue
        lines.append(line)

    cleaned: list[str] = []
    for line in lines:
        cleaned.append(line)
        if OPTION_C_PATTERN.match(line):
            cleaned.append("")

    return "\n".join(cleaned).strip("\n")
