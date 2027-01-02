import os
from groq import Groq
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

# Model configuration
GROQ_MODEL = "openai/gpt-oss-120b"
GEMINI_MODEL = "gemini-3.5-flash-lite"
RETRIEVAL_THRESHOLD = 0.77

# Groq client
groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Gemini retry configuration
gemini_http_options = types.HttpOptions(
    retry_options=types.HttpRetryOptions(
        attempts=4,
        initial_delay=1.0,
        max_delay=8.0,
        exp_base=2.0,
        jitter=0.2,
        http_status_codes=[408, 429, 500, 502, 503, 504, 529]
    )
)

# Gemini client
gemini_client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=gemini_http_options
)