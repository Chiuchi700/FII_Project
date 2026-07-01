import html
import re
from bs4 import BeautifulSoup


def extrair_id_documento(html_content):
    soup = BeautifulSoup(
        html_content,
        "html.parser"
    )

    conteudo = soup.find(
        "pre",
        id="conteudoDetalhe"
    )

    if conteudo is None:
        return None

    texto = html.unescape(
        conteudo.get_text()
    )

    match = re.search(
        r"id=(\d+)",
        texto
    )

    if not match:
        return None

    return match.group(1)