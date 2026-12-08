Investigar:

paddleocr setup
Usar onnx en lugar de paddle: https://github.com/arkangelai/paddleocr

## Ejecutar en CPU o GPU

PaddlePaddle se compila en builds separados (CPU y CUDA), así que el wheel se elige al
instalar con los grupos de dependencias `cpu` y `gpu`. No hace falta editar
`pyproject.toml`.

```bash
just cpu        # instala/sincroniza el build CPU (por defecto)
just gpu        # instala/sincroniza el build GPU (CUDA 12.6, ~1 GB)

just ocr        # ejecuta scripts/parse_printed_text.py
just device     # comprueba el build de Paddle y si ve la GPU
```

El device se autodetecta en runtime: si el build instalado tiene CUDA y hay GPU, usa
`gpu`; si no, cae a `cpu`. Para forzarlo:

```bash
$env:OCR_DEVICE = "cpu"   # PowerShell
just ocr
```

Equivalente sin `just`:

```bash
uv sync --no-default-groups --group cpu   # o --group gpu
uv run --no-sync python scripts/parse_printed_text.py
```

> Tras `just gpu`, usa `just ocr` o `uv run --no-sync ...`. Un `uv run` normal vuelve a
> sincronizar el grupo CPU por defecto.