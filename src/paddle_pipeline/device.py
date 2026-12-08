import os


def resolve_device() -> str:
    """Devuelve "cpu" o "gpu" según el build de Paddle instalado.

    Se puede forzar con la variable de entorno OCR_DEVICE=cpu|gpu.
    """
    override = os.environ.get("OCR_DEVICE")
    if override:
        return override.lower()

    import paddle

    if paddle.is_compiled_with_cuda() and paddle.device.cuda.device_count() > 0:
        return "gpu"
    return "cpu"
