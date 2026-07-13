import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ==========================
# Groq Configuration
# ==========================
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")

# ==========================
# Model Parameters
# ==========================
TEMPERATURE = float(os.getenv("TEMPERATURE", 0.3))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", 1024))