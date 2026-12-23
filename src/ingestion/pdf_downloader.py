import base64
from pathlib import Path

import requests


def baixar_pdf(url: str, caminho: Path):

    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=(10, 180)
    )

    response.raise_for_status()

    conteudo = response.content

    # A resposta pode vir como PDF direto ou codificada em base64
    if not conteudo.startswith(b"%PDF"):
        try:
            conteudo = base64.b64decode(conteudo)
        except ValueError:
            conteudo = b""

    if not conteudo.startswith(b"%PDF"):
        raise ValueError(f"A resposta não é um PDF válido: {url}")

    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_bytes(conteudo)

    print(f"✔ {caminho}")