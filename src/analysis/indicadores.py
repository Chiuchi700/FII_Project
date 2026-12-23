from pathlib import Path

INSTRUCOES = """Você vai extrair indicadores de um relatório gerencial de FII de logística.
Use somente o texto abaixo. Não calcule nem estime valores.
Responda apenas com um JSON, uma chave por indicador, no formato:
{"valor": ..., "unidade": ..., "pagina": ..., "trecho": ...}
Se o indicador não estiver no texto, use "valor": "não disponível".

Indicadores: dividendo_por_cota, dividend_yield, valor_patrimonial_por_cota,
p_vp, vacancia_fisica, vacancia_financeira, inadimplencia, alavancagem,
liquidez_diaria, resultado_por_cota

RELATÓRIO:
"""


def gerar_prompts(
    origem="data/processed/texts",
    destino="data/processed/prompts"
):
    Path(destino).mkdir(parents=True, exist_ok=True)

    for arquivo in sorted(Path(origem).glob("*.txt")):
        saida = Path(destino) / f"{arquivo.stem}_prompt.txt"
        texto = arquivo.read_text(encoding="utf-8")
        saida.write_text(INSTRUCOES + texto, encoding="utf-8")
        print(saida)


if __name__ == "__main__":
    gerar_prompts()