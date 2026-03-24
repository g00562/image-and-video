# AI Creator

Generate images and videos using free AI models — FLUX, Gemini Image, and Wan 2.1.

## Setup

1. Install dependencies
   pip install -r requirements.txt

2. Add your API keys to .env
   - HUGGINGFACE_API_KEY=hf_...
   - GROQ_API_KEY=gsk_...
   - GOOGLE_API_KEY=AIza_...

3. Run the server
   uvicorn app.main:app --reload

4. Open browser
   http://localhost:8000

## API Keys (all free, email only)
- HuggingFace → huggingface.co → Settings → Access Tokens
- Groq        → console.groq.com → API Keys
- Google      → aistudio.google.com → Get API Key
