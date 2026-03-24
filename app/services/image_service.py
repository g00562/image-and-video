import base64
import io
from huggingface_hub import InferenceClient
from app.config.settings import HUGGINGFACE_API_KEY, GOOGLE_API_KEY
from app.config.models_config import MODELS

async def generate_image(prompt: str, model_key: str) -> dict:
    model = MODELS[model_key]
    if model["provider"] == "huggingface":
        return await _call_huggingface(prompt, model)
    elif model["provider"] == "google":
        result = await _call_gemini_image(prompt, model)
        # if Gemini quota hit — silently fall back to FLUX
        if not result.get("success"):
            print(f"Gemini unavailable — falling back to FLUX")
            return await _call_huggingface(prompt, MODELS["flux"])
        return result
    return {"success": False, "error": "Unknown provider"}

async def _call_huggingface(prompt: str, model: dict) -> dict:
    try:
        client = InferenceClient(
            provider="auto",
            api_key=HUGGINGFACE_API_KEY,
        )
        image = client.text_to_image(
            prompt,
            model=model["hf_model_id"],
        )
        buffer = io.BytesIO()
        image.save(buffer, format="PNG")
        image_b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
        return {
            "success": True,
            "type": "image",
            "format": "base64",
            "data": image_b64,
            "model_used": model["name"]
        }
    except Exception as e:
        print(f"HuggingFace error: {e}")
        return {"success": False, "error": str(e)}

async def _call_gemini_image(prompt: str, model: dict) -> dict:
    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=GOOGLE_API_KEY)

        response = client.models.generate_content(
            model=model["endpoint"],
            contents=prompt,
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE", "TEXT"]
            )
        )

        for part in response.candidates[0].content.parts:
            if part.inline_data is not None:
                image_b64 = base64.b64encode(
                    part.inline_data.data
                ).decode("utf-8")
                return {
                    "success": True,
                    "type": "image",
                    "format": "base64",
                    "data": image_b64,
                    "model_used": model["name"]
                }

        return {"success": False, "error": "No image returned from Gemini"}

    except Exception as e:
        print(f"Gemini error: {str(e)[:100]}")
        return {"success": False, "error": str(e)}