import os
from pathlib import Path

from dotenv import load_dotenv

class Settings:
    PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent
    load_dotenv(PROJECT_ROOT / ".env", override=False)

    BASE_URL: str = os.getenv("BASE_URL")
    NAUKRI_EMAIL: str = os.getenv("NAUKRI_EMAIL")
    NAUKRI_PASSWORD: str = os.getenv("NAUKRI_PASSWORD")
