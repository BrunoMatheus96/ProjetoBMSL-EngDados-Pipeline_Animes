import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

config = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("PORTA"),
    "dbname": os.getenv("DATABASE"),
    "user": os.getenv("USUARIO"),
    "password": os.getenv("SENHA"),
}

# mostra tudo, menos a senha
for chave, valor in config.items():
    if chave != "password":
        print(chave, "=", repr(valor))
print("tamanho da senha:", len(config["password"] or ""))

try:
    psycopg2.connect(**config).close()
    print("Conectou!")
except UnicodeDecodeError as erro:
    print(erro.object.decode("cp1252"))  # a mensagem real do PostgreSQL