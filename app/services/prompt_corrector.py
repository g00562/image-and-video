from groq import Groq
from app.config.settings import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """You are an expert AI image and video prompt engineer.
Your job is to improve the user's prompt for AI generation.
Rules:
- Keep the user's original intent and meaning
- Fix grammar and spelling
- Add style, lighting, quality, and detail keywords
- Keep it under 200 words
- Return ONLY the improved prompt — no explanation, no extra text"""

def correct_prompt(raw_prompt: str, output_type: str, model: str) -> str:
    try:
        extra = ""
        if output_type == "video":
            extra = "Also add motion-related keywords like smooth motion, cinematic, fluid animation."
        if model == "gemini_image":
            extra += " Add: clean design, sharp text, high contrast."
        if model == "flux":
            extra += " Add: highly detailed, 4K, sharp focus."

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT + " " + extra},
                {"role": "user",   "content": raw_prompt}
            ],
            max_tokens=300
        )
        corrected = response.choices[0].message.content.strip()
        return corrected if corrected else raw_prompt

    except Exception as e:
        print(f"Prompt correction failed: {e}")
        return raw_prompt