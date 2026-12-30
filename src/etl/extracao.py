import requests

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

    return personagens_json
