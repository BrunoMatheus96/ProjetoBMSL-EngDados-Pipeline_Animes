import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]

# Carrega o .env pelo caminho absoluto, independente de onde o script é executado
load_dotenv(BASE_DIR / ".env")

BASE_API = os.getenv("BASE_API")

PATH_DATA_BRONZE = BASE_DIR / "data" / "bronze"
PATH_PERSONAGENS_JSON = PATH_DATA_BRONZE / "personagens.json"

PATH_DATA_PRATA = BASE_DIR / "data" / "prata"

REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))