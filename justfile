set shell := ["powershell", "-NoProfile", "-Command"]

# Instala el build CPU de PaddlePaddle y sincroniza el entorno
cpu:
	uv sync --no-default-groups --group cpu

# Instala el build GPU (CUDA 12.6) de PaddlePaddle y sincroniza el entorno
gpu:
	uv sync --no-default-groups --group gpu

# Muestra la versión de Paddle y si el build instalado tiene CUDA
device:
	uv run --no-sync python scripts/test_gpu_available.py