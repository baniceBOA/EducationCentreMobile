import os
from pathlib import Path
from dotenv import load_dotenv

# Find the root directory (where .env lives)
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

# Load variables from .env if it exists
load_dotenv(dotenv_path=ENV_PATH)

class Settings:
    """Centralized settings for the KivyMD application."""
    
    API_BASE_URL: str = os.getenv("API_BASE_URL", "http://127.0.0.1:5000/api/mobile")
    DEBUG: bool = os.getenv("DEBUG_MODE", "False").lower() == "true"
    
    # You can add mobile-specific settings here
    APP_NAME: str = "Education Centre Mobile"
    VERSION: str = "0.1.0"

# Instantiate as a singleton
settings = Settings()