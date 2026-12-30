import pandas as pd

from src.utils.utils_log import get_logger

log = get_logger(__name__)


def validar_dados(df: pd.DataFrame, total_esperado: int) -> None:
    if len(df) != total_esperado:
        raise ValueError(f"Esperado {total_esperado} personagens, veio {len(df)}")

    alturas = df["altura_classico_max_cm"].dropna()
    fora = alturas[(alturas < 10) | (alturas > 300)]
    if not fora.empty:
        log.warning("Alturas suspeitas: %s", fora.tolist())
