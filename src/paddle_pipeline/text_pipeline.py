from collections.abc import Callable, Sequence

# Un pipeline de texto: recibe texto y devuelve texto.
TextPipeline = Callable[[str], str]


def apply_text_pipelines(text: str, pipelines: Sequence[TextPipeline]) -> str:
    """Aplica una lista de pipelines de texto en orden."""
    for pipeline in pipelines:
        text = pipeline(text)
    return text
