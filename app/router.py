from fastapi import APIRouter
from pydantic import BaseModel
from app.services.prompt_corrector import correct_prompt
from app.services.model_router import select_model
from app.services.image_service import generate_image
from app.services.video_service import generate_video
from app.services.fallback_service import run_fallback
from app.utils.image_utils import save_base64_image
from app.utils.file_utils import save_base64_video
from app.utils.response_utils import success_response, error_response

api_router = APIRouter()

class GenerateRequest(BaseModel):
    prompt: str
    output_type: str
    mode: str
    manual_model: str = ""

@api_router.post("/generate")
async def generate(req: GenerateRequest):

    # Step 1: select model
    model_key = select_model(req.prompt, req.output_type, req.mode, req.manual_model)

    # Step 2: correct prompt
    corrected = correct_prompt(req.prompt, req.output_type, model_key)

    # Step 3: generate image
    if req.output_type == "image":
        result = await generate_image(corrected, model_key)

        if not result.get("success") and model_key == "flux":
            result = await run_fallback(corrected)

        if result.get("success"):
            file_url = save_base64_image(result["data"])
            return success_response({
                "output_type": "image",
                "url": file_url,
                "model_used": result["model_used"],
                "corrected_prompt": corrected,
                "original_prompt": req.prompt,
                "fallback_used": result.get("fallback_used", False)
            })

        return error_response(result.get("error", "Image generation failed"))

    # Step 4: generate video
    elif req.output_type == "video":
        result = await generate_video(corrected)

        if result.get("success"):
            file_url = await save_base64_video(result["data"])
            return success_response({
                "output_type": "video",
                "url": file_url,
                "model_used": result["model_used"],
                "corrected_prompt": corrected,
                "original_prompt": req.prompt
            })

        return error_response(result.get("error", "Video generation failed"))

    return error_response("Invalid output type — must be image or video")

@api_router.get("/models")
def get_models():
    from app.config.models_config import IMAGE_MODELS, VIDEO_MODELS
    return {
        "image_models": {k: v["label"] for k, v in IMAGE_MODELS.items()},
        "video_models": {k: v["label"] for k, v in VIDEO_MODELS.items()}
    }