IMAGE_KEYWORD_RULES = [
    {
        "keywords": ["logo", "text", "typography", "sign", "font", "label",
                     "poster", "banner", "title", "caption", "word"],
        "model": "gemini_image"
    },
    {
        "keywords": ["photo", "realistic", "portrait", "face", "person",
                     "human", "skin", "natural", "real"],
        "model": "flux"
    },
    {
        "keywords": ["art", "painting", "fantasy", "concept", "illustration",
                     "anime", "cartoon", "drawing", "sketch"],
        "model": "sdxl"
    },
    {
        "keywords": ["product", "commercial", "brand", "clean", "minimal",
                     "white background", "studio"],
        "model": "gemini_image"
    },
]

IMAGE_DEFAULT_MODEL = "flux"
VIDEO_DEFAULT_MODEL = "wan21"