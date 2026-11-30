from dotenv import load_dotenv
import os

load_dotenv()

# LLM Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = "openai/gpt-oss-20b"
GROQ_BASE_URL = "https://api.groq.com/openai/v1"

# Text-to-Speech Configuration
VOICE_RATE = 170
VOICE_VOLUME = 1.0

# Speech-to-Text Configuration
WHISPER_MODEL = "base"

# Audio Recording
SAMPLE_RATE = 16000
CHANNELS = 1
RECORD_SECONDS = 5