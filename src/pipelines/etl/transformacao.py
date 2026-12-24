import json
import pandas as pd

from pathlib import Path

from src.configuracoes.configuracoes import PATH_DATA_PRATA, PATH_PERSONAGENS_JSON
from src.utils.utils_log import get_logger

log = get_logger(__name__)

colunas_traduzidas = {
    "id": "id",
    "name": "nome",
    "personal.sex": "sexo",
    "personal.clan": "cla",
    "personal.tailedBeast": "besta_com_cauda",
    "personal.kekkeiGenkai": "kekkei_genkai",
    "personal.occupation": "ocupacoes",
    "personal.affiliation": "afiliacoes",
    "jutsu": "jutsus",
    "natureType": "naturezas",
    "rank.ninjaRegistration": "registro_ninja",
}


def transformar_em_dataframe(path: Path = PATH_PERSONAGENS_JSON) -> pd.DataFrame:

    if not path.is_file():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")

    with open(path, encoding="utf-8") as arquivo_json:
        data = json.load(arquivo_json)

    df_bronze = pd.json_normalize(data["characters"])
    log.info("\nℹ️DataFrame criado com %s linha(s)", len(df_bronze))
    return df_bronze


def transformar_lista_para_texto(valor):
    if isinstance(valor, list):
        return ", ".join(valor)
    return valor


def transform_salvar_na_pasta_prata(
    df_transform: pd.DataFrame,
    path: Path = PATH_PERSONAGENS_JSON,
) -> Path:
    """Salva o DataFrame transformado em data/prata no formato parquet."""
    path.parent.mkdir(parents=True, exist_ok=True)
    df_transform.to_parquet(path, index=False)
    log.info("\nℹ️Arquivo processado salvo em %s", path)
    return path


def transformar_dados() -> pd.DataFrame:  # sem parâmetro
    df_bronze = transformar_em_dataframe()  # lê

    # colunas de idade e rank, uma para cada fase
    fases = [
        c
        for c in df_bronze.columns
        if c.startswith(("personal.age.", "rank.ninjaRank."))
    ]

    df = df_bronze.reindex(columns=list(colunas_traduzidas) + fases)
    df = df.rename(columns=colunas_traduzidas)
    df = df.rename(
        columns=lambda c: c.replace("personal.age.", "idade_").replace(
            "rank.ninjaRank.", "rank_"
        )
    )

    for coluna in df.columns:
        df[coluna] = df[coluna].map(transformar_lista_para_texto)

    df = df.drop_duplicates(subset="id")
    transform_salvar_na_pasta_prata(df)  # salva
    log.info("\n✅Transformações realizadas com sucesso")
    return df
