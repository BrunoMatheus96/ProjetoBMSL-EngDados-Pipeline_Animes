import pandas as pd

from src.configuracoes.configuracoes import PATH_CSV_POR_CLA
from src.utils.utils_log import get_logger

log = get_logger(__name__)


def entregar_dados(df: pd.DataFrame) -> None:
    PATH_CSV_POR_CLA.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PATH_CSV_POR_CLA, index=False, sep=";", encoding="utf-8-sig")
    log.info("\n✅CSV gerado em %s", PATH_CSV_POR_CLA)
