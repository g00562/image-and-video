MODELS = {
    "flux": {
        "name": "FLUX.1-schnell",
        "provider": "huggingface",
        "hf_model_id": "black-forest-labs/FLUX.1-schnell",
        "type": "image",
        "label": "FLUX — best quality"
    },
    "sdxl": {
        "name": "Stable Diffusion XL",
        "provider": "huggingface",
        "hf_model_id": "stabilityai/stable-diffusion-xl-base-1.0",
        "type": "image",
        "label": "SDXL — stable diffusion"
    },
    "gemini_image": {
        "name": "Gemini 2.5 Flash Image",
        "provider": "google",
        "endpoint": "gemini-2.5-flash-image",
        "type": "image",
        "label": "Gemini — text in images"
    },
    "wan21": {
        "name": "Wan 2.2",
        "provider": "huggingface",
        "hf_model_id": "Wan-AI/Wan2.2-TI2V-5B",
        "type": "video",
        "label": "Wan 2.2 — free video"
    },
}

IMAGE_MODELS = {k: v for k, v in MODELS.items() if v["type"] == "image"}
VIDEO_MODELS = {k: v for k, v in MODELS.items() if v["type"] == "video"}