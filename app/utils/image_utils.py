import base64
import uuid
import os
from PIL import Image
import io

OUTPUT_DIR = "static/outputs/images"

def save_base64_image(b64_data: str) -> str:
    image_bytes = base64.b64decode(b64_data)
    image = Image.open(io.BytesIO(image_bytes))

    filename = f"{uuid.uuid4().hex}.png"
    filepath = os.path.join(OUTPUT_DIR, filename)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    image.save(filepath, format="PNG")
    return f"/static/outputs/images/{filename}"