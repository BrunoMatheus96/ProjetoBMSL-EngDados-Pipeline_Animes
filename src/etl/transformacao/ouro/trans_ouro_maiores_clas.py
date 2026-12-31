import pandas as pd
import re
import unicodedata

from src.configuracoes.configuracoes import PATH_DATA_PRATA
from src.utils.utils_log import get_logger

log = get_logger(__name__)


def ler_arquivo_df():
    df_prata = pd.read_parquet(PATH_DATA_PRATA)

    return df_prata


def separar_com_e_sem_cla(df_prata: pd.DataFrame):
    cla = df_prata["cla"]
    sem_cla = cla.isna() | (cla.str.strip() == "")

    log.info("\nℹ️Personagens sem clã: %s", sem_cla.sum())

    return df_prata[~sem_cla], df_prata[sem_cla]


def contar_por_cla(com_cla: pd.DataFrame) -> pd.DataFrame:
    df = com_cla[["id", "cla"]].copy()

    # exceção: a origem diferencia este clã
    df["cla"] = df["cla"].str.replace(
        "Fūma (Land of Sound)", "Fūma - Land of Sound", regex=False
    )

    df = df[~df["cla"].str.contains("Presumed", na=False)]
    
    df["cla"] = df["cla"].str.replace(r"\(.*?\)", "", regex=True).str.split(",")

    df = df.explode("cla")
    
    df["cla"] = (
        df["cla"]
        .str.strip()
        .str.replace(r"\s+(?:clan|family)$", "", regex=True, case=False)
    )

    return (
        df.drop_duplicates(subset=["id", "cla"])
        .groupby("cla")
        .size()
        .reset_index(name="total_personagens")
        .sort_values(["total_personagens", "cla"], ascending=[False, True])
    )


def adicionar_sem_cla(ranking: pd.DataFrame, total_sem_cla: int) -> pd.DataFrame:
    linha = pd.DataFrame([{"cla": "Sem clã", "total_personagens": total_sem_cla}])
    return pd.concat([linha, ranking], ignore_index=True)

def chave_cla(nome: str) -> str:
    texto = re.sub(r"\(.*?\)|\b(?:clan|family)\b", "", nome.lower())
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", texto)


def verificar_clas_unicos(ranking: pd.DataFrame) -> None:
    chaves = ranking["cla"].map(chave_cla)
    repetidos = ranking.loc[chaves.duplicated(keep=False), "cla"].tolist()

    if repetidos:
        raise ValueError(f"Clãs com grafias diferentes: {repetidos}")
