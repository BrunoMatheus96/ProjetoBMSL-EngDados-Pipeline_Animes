import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]

# Carrega o .env pelo caminho absoluto, independente de onde o script é executado
load_dotenv(BASE_DIR / ".env")

BASE_API = os.getenv("BASE_API")

PATH_DATA_BRONZE = BASE_DIR / "data" / "bronze" / "ingestao_personagens.json"

PATH_DATA_PRATA = BASE_DIR / "data" / "prata" / "prata_personagens.parquet"

PATH_ENTREGAS = BASE_DIR / "data" / "entregas"
PATH_CSV_POR_CLA = PATH_ENTREGAS / "ouro_personagens_por_cla.csv"

REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))

DATABASE = os.getenv("DATABASE")
USUARIO = os.getenv("USUARIO")
SENHA = os.getenv("SENHA")
PORTA = os.getenv("PORTA")
DB_HOST = os.getenv("DB_HOST")