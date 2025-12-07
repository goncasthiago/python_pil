import os
import imghdr
from PIL import Image

input_folder = "/home/student/images/"
output_folder = "/opt/icons/"

# Garante que a pasta de destino existe
os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    input_path = os.path.join(input_folder, filename)

    if not os.path.isfile(input_path):
        continue

    # Detecta tipo real do arquivo (tiff, jpeg, png, etc.)
    detected_type = imghdr.what(input_path)

    if detected_type is None:
        print(f"Ignorando (não é imagem): {filename}")
        continue

    # Se for TIFF mas não tiver extensão .tiff
    if detected_type == "tiff" and not filename.lower().endswith((".tiff", ".tif")):
        new_filename = filename + ".tiff"
        new_path = os.path.join(input_folder, new_filename)

        print(f"Corrigindo extensão: {filename} → {new_filename}")
        os.rename(input_path, new_path)
        input_path = new_path
        filename = new_filename

    # Agora abre sabendo que é imagem válida
    with Image.open(input_path) as img:
        # Converte para RGB se necessário (JPEG não aceita 1, L, LA, P…)
        if img.mode not in ("RGB", "RGBA"):
            img = img.convert("RGB")
        elif img.mode == "RGBA":
            img = img.convert("RGB")

        # Rotaciona 90° clockwise
        img = img.rotate(-90, expand=True)

        # Redimensiona
        img = img.resize((128, 128))

        # Nome final em JPEG
        output_filename = os.path.splitext(filename)[0] + ".jpeg"
        output_path = os.path.join(output_folder, output_filename)

        img.save(output_path, "JPEG")
        print(f"✔️ Processado: {output_filename}")

print("🎉 Finalizado!")