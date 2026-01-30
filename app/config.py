import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/fintech_db")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    ENV: str = os.getenv("ENV", "development")
    DEBUG: bool = ENV == "development"

settings = Settings()
