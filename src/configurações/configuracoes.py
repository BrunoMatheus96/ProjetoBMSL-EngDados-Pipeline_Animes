import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]

# Carrega o .env pelo caminho absoluto, independente de onde o script é executado
load_dotenv(BASE_DIR / ".env")

BASE_API = os.getenv("BASE_API")

PATH_DATA_RAW = BASE_DIR / "data" / "raw"
PATH_DATA_PROCESSADO = BASE_DIR / "data" / "processed"
PATH_DATA_RAW_PERSONAGENS = PATH_DATA_RAW / "naruto_personagens.json"

REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))