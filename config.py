import os
from pathlib import Path
from dotenv import load_dotenv

# Project Root
BASE_DIR = Path(__file__).resolve().parent

# Load .env
load_dotenv(BASE_DIR / ".env")


class Config:
    """
    Central configuration for the application.
    """

    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

    UPLOAD_FOLDER = BASE_DIR / "uploads"

    CHROMA_DB_DIR = BASE_DIR / "chroma_db"

    ALLOWED_EXTENSIONS = ["pdf", "txt", "csv"]

    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200

    EMBEDDING_MODEL = "all-MiniLM-L6-v2"

    GEMINI_MODEL = "gemini-2.5-flash"

    MAX_FILE_SIZE_MB = 25