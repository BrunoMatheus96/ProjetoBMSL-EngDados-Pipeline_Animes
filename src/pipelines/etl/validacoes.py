import pandas as pd

from src.utils.utils_log import get_logger

log = get_logger(__name__)

def validar_dados(df: pd.DataFrame, total_esperado: int) -> None:
    # erros graves: param o pipeline
    if df["id"].isna().any():
        raise ValueError("Há personagem sem id")
    if not df["id"].is_unique:
        raise ValueError("Há id repetido")
    if len(df) != total_esperado:
        raise ValueError(f"Esperado {total_esperado} personagens, veio {len(df)}")

    # suspeitas: só avisam
    validos = {"Masculino", "Feminino", "Vários", "Outro"}
    inesperados = set(df["sexo"].dropna()) - validos
    if inesperados:
        log.warning("Valores inesperados em sexo: %s", inesperados)

    alturas = df["altura_classico_max_cm"].dropna()
    fora = alturas[(alturas < 10) | (alturas > 300)]
    if not fora.empty:
        log.warning("Alturas suspeitas: %s", fora.tolist())