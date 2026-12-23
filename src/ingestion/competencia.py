import re
import unicodedata

import pymupdf as fitz

MESES = ["jan", "fev", "mar", "abr", "mai", "jun",
         "jul", "ago", "set", "out", "nov", "dez"]

PADRAO = re.compile(
    r"\b(janeiro|fevereiro|marco|abril|maio|junho|julho|agosto|setembro|"
    r"outubro|novembro|dezembro|jan|fev|mar|abr|mai|jun|jul|ago|set|out|nov|dez)"
    r"(?:(?:\s+de\s+|\s+)(20\d{2})|\s*[/\-]\s*(20\d{2}|\d{2}))\b"
)


def identificar_competencia(pdf_path, data_publicacao):
    """Retorna (AAAA-MM, origem)."""
    with fitz.open(pdf_path) as documento:
        texto = " ".join(
            documento[i].get_text() for i in range(min(2, len(documento)))
        )

    texto = unicodedata.normalize("NFKD", texto)
    texto = texto.encode("ascii", "ignore").decode().lower()

    publicacao = data_publicacao.year * 12 + data_publicacao.month - 1

    for mes, ano_a, ano_b in PADRAO.findall(texto):
        ano = int(ano_a or ano_b)
        ano = ano + 2000 if ano < 100 else ano
        numero = MESES.index(mes[:3]) + 1

        # aceita só datas até 3 meses antes da publicação
        if 0 <= publicacao - (ano * 12 + numero - 1) <= 3:
            return f"{ano}-{numero:02d}", "relatorio"

    ano, mes = divmod(publicacao - 1, 12)
    return f"{ano}-{mes + 1:02d}", "estimada"