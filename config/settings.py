import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    API_KEY = os.getenv("GEMINI_API_KEY")
    MODEL = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    )

    @classmethod
    def validate(cls):
        if not cls.API_KEY:
            raise ValueError("API KEY not found.")

        if not cls.MODEL:
            raise ValueError("Model not found.")

        return True