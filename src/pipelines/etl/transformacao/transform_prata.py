import json
import pandas as pd
import re

from pathlib import Path

from src.schemas.schema_prata import schema_prata
from src.schemas.schema_bronze import schema_bronze

from src.pipelines.etl.validacoes import validar_dados
from src.configuracoes.configuracoes import (
    PATH_DATA_BRONZE,
    PATH_PERSONAGENS_JSON,
    PATH_PERSONAGENS_PARQUET,
)
from src.utils.utils_log import get_logger

log = get_logger(__name__)

IDS_DUPLICADOS = [1189, 1190]  # Soul Tao, mesma imagem do id 1168

conjunto_essencial = {
    "id",
    "name",
    "personal.birthdate",
    "personal.sex",
    "family.father",
    "family.mother",
    "family.son",
    "family.daughter",
    "family.wife",
    "family.adoptive son",
    "family.godfather",
    "personal.age.Part I",
    "personal.age.Part II",
    "personal.age.Academy Graduate",
    "personal.kekkeiGenkai",
    "personal.tailedBeast",
    "personal.clan",
    "rank.ninjaRank.Part I",
    "rank.ninjaRank.Part II",
    "rank.ninjaRank.Gaiden",
    "rank.ninjaRegistration",
}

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
    "personal.species": "especie",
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


def limpar_item(item: str) -> str:
    if item.lstrip().startswith("<a "):
        return ""
    item = re.sub(r"File:.*?\.(?:svg|png)\s*", "", item)
    item = re.sub(r'"[^"]*" is not in the list.*', "", item, flags=re.DOTALL)
    return item.strip()


def achatar_estruturas_aninhadas(valor):
    if isinstance(valor, dict):
        return ", ".join(f"{fase}: {item}" for fase, item in valor.items())
    if isinstance(valor, list):
        itens = [limpar_item(item) for item in valor]
        return ", ".join(item for item in itens if item)
    if isinstance(valor, str):
        return limpar_item(valor)
    return valor


def limpar_texto(valor):
    if isinstance(valor, str):
        return " ".join(valor.split())
    return valor


def padronizar_dados(df: pd.DataFrame) -> pd.DataFrame:
    for coluna in df.columns:
        df[coluna] = df[coluna].map(limpar_texto)

    df = df.replace("", pd.NA)
    df["sexo"] = df["sexo"].replace(
        {
            "Male": "Masculino",
            "Female": "Feminino",
            "Various": "Vários",
            "Other": "Outro",
        }
    )
    return df


def tratar_duplicacoes(df: pd.DataFrame) -> pd.DataFrame:
    antes = len(df)
    df = df.drop_duplicates(subset="id")
    df = df[~df["id"].isin(IDS_DUPLICADOS)]
    log.info("Duplicatas removidas: %s", antes - len(df))
    return df


# Função auxiliar da tipar_colunas
def extrair_numeros(valor) -> list:
    if pd.isna(valor):
        return []
    texto = re.sub(r"\(.*?\)", "", valor)
    return [float(n) for n in re.findall(r"\d+(?:\.\d+)?", texto)]


def tipar_colunas(df: pd.DataFrame) -> pd.DataFrame:
    # coluna: (sufixo, tipo)
    regras = {
        "altura_classico": ("_cm", "Float64"),
        "altura_shippuden": ("_cm", "Float64"),
        "altura_blank_period": ("_cm", "Float64"),
        "peso_classico": ("_kg", "Float64"),
        "peso_shippuden": ("_kg", "Float64"),
        "periodo_idade_classico": ("", "Int64"),
        "periodo_idade_shippuden": ("", "Int64"),
        "idade_de_graduacao": ("", "Int64"),
    }

    for coluna, (sufixo, tipo) in regras.items():
        numeros = df[coluna].map(extrair_numeros)
        df[f"{coluna}_min{sufixo}"] = numeros.map(
            lambda n: min(n) if n else None
        ).astype(tipo)
        df[f"{coluna}_max{sufixo}"] = numeros.map(
            lambda n: max(n) if n else None
        ).astype(tipo)

    return df


def transform_salvar_na_pasta_prata(
    df_transform: pd.DataFrame,
    path: Path = PATH_PERSONAGENS_PARQUET,
) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    df_transform.to_parquet(path, index=False)

    log.info("\nℹ️Arquivo processado salvo em %s", path)
    return path


def transformar_dados(path_bronze: Path = PATH_PERSONAGENS_JSON) -> pd.DataFrame:
    df_bronze = transformar_em_dataframe(path_bronze)  # lê
    schema_bronze.validate(df_bronze, lazy=True)

    ausentes = set(colunas_traduzidas) - set(df_bronze.columns)

    if ausentes:
        log.warning("\n⚠️Colunas ausentes na origem: %s", sorted(ausentes))

    if conjunto_essencial & ausentes:
        raise ValueError(
            f"Colunas essenciais ausentes: {conjunto_essencial & ausentes}"
        )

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
        df[coluna] = df[coluna].map(achatar_estruturas_aninhadas)

    df = padronizar_dados(df)
    df = tratar_duplicacoes(df)
    df = tipar_colunas(df)

    entrada, saida = len(df_bronze), len(df)

    log.info(
        "\nℹ️Linhas: entraram %s, saíram %s, descartadas %s",
        entrada,
        saida,
        entrada - saida,
    )

    esperado = df_bronze["id"].nunique() - len(IDS_DUPLICADOS)
    validar_dados(df, esperado)

    df = schema_prata.validate(df, lazy=True)

    transform_salvar_na_pasta_prata(df)  # salva
    log.info("\n✅Transformações realizadas com sucesso")
    return df
