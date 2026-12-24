import requests

from src.configuracoes.configuracoes import BASE_API, REQUEST_TIMEOUT


def get_personagens() -> dict:
    personagens = []
    pagina = 1

    while True:
        resposta = requests.get(
            f"{BASE_API}/characters",
            params={"page": pagina, "limit": 100},
            timeout=REQUEST_TIMEOUT,
        )
        resposta.raise_for_status()
        dados = resposta.json()

        if not dados["characters"]:  # não há mais páginas
            break

        personagens.extend(dados["characters"])

        if len(personagens) >= dados["total"]:  # já pegou todos
            break

        pagina += 1

    return {"characters": personagens, "total": len(personagens)}
