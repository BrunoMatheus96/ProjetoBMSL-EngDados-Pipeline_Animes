import requests

from src.configurações.configuracoes import BASE_API, REQUEST_TIMEOUT


def get_personagens() -> dict:
    api = requests.get(f"{BASE_API}/characters",  timeout=REQUEST_TIMEOUT)
    api.raise_for_status()

    return api.json()
