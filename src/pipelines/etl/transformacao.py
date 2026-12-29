import json
import pandas as pd

from pathlib import Path

from src.configuracoes.configuracoes import (
    PATH_PERSONAGENS_JSON,
    PATH_PERSONAGENS_PARQUET,
)
from src.utils.utils_log import get_logger

log = get_logger(__name__)

colunas_traduzidas = {
    "id": "id",
    "name": "nome",
    "images": "imagens",

    "debut.manga": "estreia_manga",
    "debut.anime": "estreia_anime",
    "debut.novel": "estreia_novel",
    "debut.movie": "estreia_filme",
    "debut.game": "estreia_jogo",
    "debut.ova": "estreia_ova",
    "debut.appearsIn": "aparece_em",

    "family.father": "pai",
    "family.mother": "mae",
    "family.son": "filho",
    "family.daughter": "filha",
    "family.wife": "esposa",
    "family.adoptive son": "filho_adotivo",
    "family.godfather": "padrinho",

    "jutsu": "jutsus",
    "natureType": "tipos_de_natureza",

    "personal.birthdate": "aniversario",
    "personal.sex": "sexo",
    "personal.age.Part I": "periodo_idade_classico",
    "personal.age.Part II": "periodo_idade_shippuden",
    "personal.age.Academy Graduate": "idade_de_graduacao",
    "personal.height.Part I": "altura_classico",
    "personal.height.Part II": "altura_shippuden",
    "personal.height.Blank Period": "altura_blank_period",
    "personal.weight.Part I": "peso_classico",
    "personal.weight.Part II": "peso_shippuden",
    "personal.bloodType": "tipo_sanguineo",
    "personal.kekkeiGenkai": "kekkei_genkai",
    "personal.classification": "classificacoes",
    "personal.tailedBeast": "besta_com_cauda",
    "personal.occupation": "ocupacoes",
    "personal.affiliation": "afiliacoes",
    "personal.team": "times",
    "personal.clan": "cla",
    "personal.titles": "titulos",

    "rank.ninjaRank.Part I": "rank_classico",
    "rank.ninjaRank.Part II": "rank_shippuden",
    "rank.ninjaRank.Gaiden": "rank_gaiden",
    "rank.ninjaRegistration": "registro_ninja",

    "tools": "ferramentas",
    "voiceActors.japanese": "dubladores_japoneses",
    "voiceActors.english": "dubladores_ingleses",
}

def transformar_em_dataframe(path: Path = PATH_PERSONAGENS_JSON) -> pd.DataFrame:

    if not path.is_file():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")

    with open(path, encoding="utf-8") as arquivo_json:
        data = json.load(arquivo_json)

    df_bronze = pd.json_normalize(data["characters"])
    log.info("\nℹ️DataFrame criado com %s linha(s)", len(df_bronze))
    return df_bronze


def transformar_para_texto(valor):
    if isinstance(valor, dict):
        return ", ".join(f"{fase}: {item}" for fase, item in valor.items())
    if isinstance(valor, list):
        return ", ".join(valor)
    return valor


def transform_salvar_na_pasta_prata(
    df_transform: pd.DataFrame,
    path: Path = PATH_PERSONAGENS_PARQUET,
) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    df_transform.to_parquet(path, index=False)

    log.info("\nℹ️Arquivo processado salvo em %s", path)
    return path


def transformar_dados() -> pd.DataFrame:  # sem parâmetro
    df_bronze = transformar_em_dataframe()  # lê

    df = df_bronze.reindex(columns=list(colunas_traduzidas))
    df = df.rename(columns=colunas_traduzidas)
    df = df.rename(
        columns=lambda c: c.replace("personal.age.", "idade_").replace(
            "rank.ninjaRank.", "rank_"
        )
    )

    df["imagem_1"] = df["imagens"].str[0]
    df["imagem_2"] = df["imagens"].str[1]
    df = df.drop(columns="imagens")

    for coluna in df.columns:
        df[coluna] = df[coluna].map(transformar_para_texto)

    df = df.drop_duplicates(subset="id")
    transform_salvar_na_pasta_prata(df)  # salva
    log.info("\n✅Transformações realizadas com sucesso")
    return df
