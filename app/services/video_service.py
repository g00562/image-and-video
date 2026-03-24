import base64
import io
import asyncio
from concurrent.futures import ThreadPoolExecutor
from huggingface_hub import InferenceClient
from app.config.settings import HUGGINGFACE_API_KEY

executor = ThreadPoolExecutor(max_workers=2)

def _generate_video_sync(prompt: str) -> dict:
    """
    Runs in a thread because InferenceClient is synchronous.
    Uses HuggingFace token routed through replicate provider.
    Costs HuggingFace monthly free credits — no extra signup needed.
    """
    try:
        client = InferenceClient(
            provider="replicate",
            api_key=HUGGINGFACE_API_KEY,
        )

        print(f"Starting video generation for prompt: {prompt[:60]}...")

        video = client.text_to_video(
            prompt,
            model="Wan-AI/Wan2.2-TI2V-5B",
        )

        print(f"Video generated. Type: {type(video)}")

        # handle different return types
        if hasattr(video, "read"):
            video_bytes = video.read()
        elif isinstance(video, bytes):
            video_bytes = video
        elif hasattr(video, "getvalue"):
            video_bytes = video.getvalue()
        else:
            video_bytes = bytes(video)

        print(f"Video size: {len(video_bytes)} bytes")

        video_b64 = base64.b64encode(video_bytes).decode("utf-8")
        return {
            "success": True,
            "type": "video",
            "format": "base64",
            "data": video_b64,
            "model_used": "Wan 2.2 via HuggingFace (free credits)"
        }

    except Exception as e:
        error_msg = str(e)
        print(f"Video generation error: {error_msg}")

        if "402" in error_msg or "credits" in error_msg.lower():
            return {
                "success": False,
                "error": "Monthly HuggingFace free credits exhausted. Resets next month."
            }
        elif "401" in error_msg or "unauthorized" in error_msg.lower():
            return {
                "success": False,
                "error": "Invalid HuggingFace API key — check your .env file"
            }
        elif "503" in error_msg or "loading" in error_msg.lower():
            return {
                "success": False,
                "error": "Model is loading, please try again in 30 seconds"
            }
        else:
            return {"success": False, "error": error_msg}


async def generate_video(prompt: str, model_key: str = "wan21") -> dict:
    """
    Async wrapper — runs the sync InferenceClient in a thread pool
    so it doesn't block the FastAPI event loop.
    """
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(executor, _generate_video_sync, prompt)
    return result