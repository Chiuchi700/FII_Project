import re
import unicodedata

NUMERACAO = re.compile(r"\(\d+\s*/\s*\d+\)")


def _normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto)
    return texto.encode("ascii", "ignore").decode().lower().strip()


def _subtitulo(linha):
    return linha.isupper() and linha.endswith(":")


def _formatar(linhas):
    """Junta as linhas quebradas pelo PDF em parágrafos e tópicos."""
    # pula a tabela de indicadores que vem antes do texto
    for inicio, linha in enumerate(linhas):
        if _subtitulo(linha) or linha.startswith("•") or len(linha) >= 60:
            linhas = linhas[inicio:]
            break

    blocos = []
    novo = True

    for linha in linhas:
        if _subtitulo(linha):
            blocos.append(f"**{linha}**")
            novo = True
        elif linha.startswith("•"):
            blocos.append(f"- {linha[1:].strip()}".strip())
            novo = False
        elif novo:
            blocos.append(linha)
            novo = False
        else:
            blocos[-1] = f"{blocos[-1]} {linha}"

    return "\n\n".join(blocos)


def extrair_comentarios(texto, titulos):
    """Retorna (trecho, lista de páginas)."""
    partes = re.split(r"\[PÁGINA (\d+)\]", texto)
    titulos = [_normalizar(t) for t in titulos]
    achados = []

    for pagina, conteudo in zip(partes[1::2], partes[2::2]):
        linhas = [l.strip() for l in conteudo.splitlines() if l.strip()]

        for i, linha in enumerate(linhas):
            normalizada = _normalizar(linha)

            if len(normalizada) < 60 and any(t in normalizada for t in titulos):
                numerado = bool(NUMERACAO.search(linha))
                achados.append((int(pagina), numerado, linhas[i + 1:]))
                break

    # com numeração (1/2, 2/2), ignora menções no sumário
    if any(numerado for _, numerado, _ in achados):
        achados = [a for a in achados if a[1]]

    if not achados:
        return None, []

    trecho = "\n\n".join(_formatar(linhas) for _, _, linhas in achados)
    return trecho, [pagina for pagina, _, _ in achados]
