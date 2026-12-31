from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy import create_engine, text

import pandas as pd

from src.utils.utils_log import get_logger
from src.configuracoes.configuracoes import DATABASE, DB_HOST, PORTA, SENHA, USUARIO

log = get_logger(__name__)


def criar_conexao_banco():
    return create_engine(
        f"postgresql+psycopg2://{USUARIO}:{quote_plus(SENHA)}@{DB_HOST}:{PORTA}/{DATABASE}"
    )


conexao_banco = criar_conexao_banco()


def carreg_no_postgresql(df: pd.DataFrame, tabela: str) -> None:
    engine = criar_conexao_banco()  # conecta só quando for carregar

    df.to_sql(name=tabela, con=engine, if_exists="replace", index=False)
    log.info("\n✅Dados carregados com sucesso no banco de dados")

    with engine.connect() as conexao:
        total = conexao.execute(text(f'SELECT COUNT(*) FROM "{tabela}"')).scalar()
    log.info("\nℹ️Total de registros na tabela: %s", total)
