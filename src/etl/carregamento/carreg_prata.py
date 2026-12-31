import pandas as pd

from pathlib import Path

from src.configuracoes.configuracoes import PATH_PERSONAGENS_PARQUET
from src.utils.utils_log import get_logger

log = get_logger(__name__)


def carreg_na_prata(
    df_transform: pd.DataFrame,
    path: Path = PATH_PERSONAGENS_PARQUET,
) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    df_transform.to_parquet(path, index=False)

    log.info("\nℹ️Arquivo processado salvo em %s", path)
    return path
