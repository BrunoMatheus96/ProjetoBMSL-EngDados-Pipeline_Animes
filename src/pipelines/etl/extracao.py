import json
import requests

from src.configuracoes.configuracoes import PATH_PERSONAGENS_JSON
from src.conectores.api_get_personagens import get_personagens
from src.utils.utils_log import get_logger

log = get_logger(__name__)


def extrair_dados() -> dict:
    try:
        personagens_json = get_personagens()
        log.info("\n✅Extração de dados concluída com sucesso")
    except requests.RequestException as e:
        log.error("\n❌Erro na requisição: %s", type(e).__name__)
        return {}

    if not personagens_json:
        log.warning("\nℹ️Nenhum dado foi retornado pela API")
        return {}

    PATH_PERSONAGENS_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(PATH_PERSONAGENS_JSON, "w", encoding="utf-8") as f:
        json.dump(personagens_json, f, indent=4, ensure_ascii=False)

    log.info("\n✅Arquivo salvo com sucesso em %s", PATH_PERSONAGENS_JSON)
    return personagens_json
