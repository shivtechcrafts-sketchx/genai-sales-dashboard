import os
from dotenv import load_dotenv
import google.generativeai as genai
from google.api_core import exceptions as google_exceptions

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "models/gemini-2.5-flash")

if not api_key:
    raise ValueError("❌ API key not found. Check .env file")

genai.configure(api_key=api_key)

FALLBACK_MODELS = [
    "models/gemini-2.5-flash",
    "models/gemini-2.5-pro",
    "models/gemini-2.0-flash",
    "models/gemini-2.0-flash-001",
    "models/gemma-3-1b-it",
]


def generate_gemini(prompt, model_key=None):
    """Generate text using Gemini with automatic fallback to available models."""
    candidate_models = [model_key] if model_key else [model_name] + [m for m in FALLBACK_MODELS if m != model_name]
    
    last_exc = None
    for candidate in candidate_models:
        if not candidate:
            continue
        try:
            model = genai.GenerativeModel(candidate)
            response = model.generate_content(prompt)
            return response.text
        except google_exceptions.NotFound:
            last_exc = f"Model {candidate} not found"
            continue
        except Exception:
            raise
    
    if last_exc:
        raise RuntimeError(f"❌ {last_exc}. Available models: {', '.join(FALLBACK_MODELS)}")
    
    raise RuntimeError("❌ No model configured for Gemini text generation")