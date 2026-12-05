"""App configuration. Secrets come only from environment variables."""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    @classmethod
    def has_key(cls):
        return bool(cls.GEMINI_API_KEY) and "your_gemini" not in cls.GEMINI_API_KEY
