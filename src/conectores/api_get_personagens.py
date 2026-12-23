import requests

from src.configurações.configuracoes import BASE_API


def get_personagens() -> dict:
    api = requests.get(f"{BASE_API}/characters")
    api.raise_for_status()

    return api.json()
