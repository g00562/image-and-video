from dotenv import load_dotenv
import os

load_dotenv()

HUGGINGFACE_API_KEY  = os.getenv("HUGGINGFACE_API_KEY", "")
GROQ_API_KEY         = os.getenv("GROQ_API_KEY", "")
GOOGLE_API_KEY       = os.getenv("GOOGLE_API_KEY", "")

# debug — prints on startup so you can confirm keys loaded
print(f"[settings] HF key loaded:          {bool(HUGGINGFACE_API_KEY)}")
print(f"[settings] Groq key loaded:        {bool(GROQ_API_KEY)}")
print(f"[settings] Google key loaded:      {bool(GOOGLE_API_KEY)}")