from app.config.keywords import IMAGE_KEYWORD_RULES, IMAGE_DEFAULT_MODEL, VIDEO_DEFAULT_MODEL

def select_model(prompt: str, output_type: str, mode: str, manual_model: str = None) -> str:
    if mode == "manual" and manual_model:
        return manual_model

    if output_type == "video":
        return VIDEO_DEFAULT_MODEL

    prompt_lower = prompt.lower()
    for rule in IMAGE_KEYWORD_RULES:
        for keyword in rule["keywords"]:
            if keyword in prompt_lower:
                return rule["model"]

    return IMAGE_DEFAULT_MODEL