from langchain_openai import ChatOpenAI

from utils.config import GROQ_API_KEY, GROQ_BASE_URL, LLM_MODEL
from utils.logger import logger

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

logger.info("Initializing Groq model...")

llm = ChatOpenAI(
    model=LLM_MODEL,
    api_key=GROQ_API_KEY,
    base_url=GROQ_BASE_URL,
    temperature=0.4
)

logger.info("Groq model initialized successfully.")