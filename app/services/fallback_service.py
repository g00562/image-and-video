from app.services.image_service import generate_image

async def run_fallback(prompt: str) -> dict:
    print("FLUX failed — trying SDXL fallback")
    result = await generate_image(prompt, "sdxl")
    if result.get("success"):
        result["fallback_used"] = True
    return result