from transformers import AutoModel, AutoTokenizer
import torch
import os
from pathlib import Path

# Configuración automática de dispositivo
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"🖥️  Usando: {device}")

if device == "cuda":
    print(f"🎮 GPU: {torch.cuda.get_device_name(0)}")
    os.environ["CUDA_VISIBLE_DEVICES"] = "0"

model_name = "deepseek-ai/DeepSeek-OCR"
tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)

model = AutoModel.from_pretrained(
    model_name,
    trust_remote_code=True,
    use_safetensors=True,
    torch_dtype=torch.bfloat16 if device == "cuda" else torch.float32,
    device_map="auto",
)
model = model.eval()

ROOT_DIR = Path(__file__).parent
prompt = """
<image>
Transcribe all the text in this image.
"""

image_file = ROOT_DIR / "imgs" / "dict.png"
output_path = ROOT_DIR / "products"
print(image_file.exists())
print(image_file)
print(ROOT_DIR)

res = model.infer(
    tokenizer,
    prompt=prompt,
    image_file=str(image_file),  # Asegúrate que sea string
    output_path=str(output_path),
    base_size=1024,
    image_size=640,
    crop_mode=True,
    save_results=True,
    test_compress=True,
)

print(f"✅ Resultado guardado en: {output_path}")