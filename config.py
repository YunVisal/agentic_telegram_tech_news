import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv(override=True)

class Config:
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    TELEGRAM_CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID")
    GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME", "gemini-3-flash-preview")
    
    @classmethod
    def validate(cls):
        """Validates that necessary environment variables are present."""
        if not cls.TELEGRAM_BOT_TOKEN:
            print("Warning: TELEGRAM_BOT_TOKEN is not set in .env. Broadcasting will be disabled.")
        if not cls.TELEGRAM_CHANNEL_ID:
            print("Warning: TELEGRAM_CHANNEL_ID is not set in .env. Broadcasting will be disabled.")
