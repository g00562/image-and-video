import base64
import uuid
import os
import aiofiles

VIDEO_OUTPUT_DIR = "static/outputs/videos"

async def save_base64_video(b64_data: str) -> str:
    video_bytes = base64.b64decode(b64_data)
    filename = f"{uuid.uuid4().hex}.mp4"
    filepath = os.path.join(VIDEO_OUTPUT_DIR, filename)
    os.makedirs(VIDEO_OUTPUT_DIR, exist_ok=True)

    async with aiofiles.open(filepath, "wb") as f:
        await f.write(video_bytes)

    print(f"Video saved: {filepath} ({len(video_bytes)} bytes)")
    return f"/static/outputs/videos/{filename}"