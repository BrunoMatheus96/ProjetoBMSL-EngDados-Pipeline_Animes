import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]

# Carrega o .env pelo caminho absoluto, independente de onde o script é executado
load_dotenv(BASE_DIR / ".env")

BASE_API = os.getenv("BASE_API")

PATH_DATA_BRONZE = BASE_DIR / "data" / "bronze"
PATH_PERSONAGENS_JSON = PATH_DATA_BRONZE / "ingestao_personagens.json"

PATH_DATA_PRATA = BASE_DIR / "data" / "prata"
PATH_PERSONAGENS_PARQUET = PATH_DATA_PRATA / "prata_personagens.parquet"

REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))

DATABASE = os.getenv("DATABASE")
USUARIO = os.getenv("USUARIO")
SENHA = os.getenv("SENHA")
PORTA = os.getenv("PORTA")
DB_HOST = os.getenv("DB_HOST")