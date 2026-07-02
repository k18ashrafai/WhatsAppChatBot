from pathlib import Path

DOCS_DIR = "./docs"
PERSIST_DIR = "./storage"

Path(DOCS_DIR).mkdir(exist_ok=True)
Path(PERSIST_DIR).mkdir(exist_ok=True)
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY not found in .env"
    )