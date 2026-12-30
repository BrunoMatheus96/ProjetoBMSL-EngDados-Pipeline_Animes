import json

from src.configuracoes.configuracoes import PATH_PERSONAGENS_JSON
from src.utils.utils_log import get_logger

log = get_logger(__name__)


def carreg_na_bronze(personagens_json: dict) -> None:
    if not personagens_json:
        raise ValueError("\nℹ️Nenhum dado para carregar na Bronze")

    PATH_PERSONAGENS_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(PATH_PERSONAGENS_JSON, "w", encoding="utf-8") as f:
        json.dump(personagens_json, f, indent=4, ensure_ascii=False)

    log.info("\n✅Arquivo salvo com sucesso em %s", PATH_PERSONAGENS_JSON)
    return PATH_PERSONAGENS_JSON
