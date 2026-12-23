from pathlib import Path

import pandas as pd
import yaml

from src.analysis.comparador import SENTIDO, classificar
from src.analysis.comentarios import extrair_comentarios


def fmt(valor):
    if valor is None or pd.isna(valor):
        return "não disponível"
    if isinstance(valor, float):
        return f"{valor:.2f}".replace(".", ",")
    return str(valor)


def concluir(p_vp, dy, vacancia, alavancagem, c):
    dados = {"P/VP": p_vp, "DY": dy, "vacância": vacancia, "alavancagem": alavancagem}
    ausentes = [nome for nome, v in dados.items() if v is None or pd.isna(v)]
    alertas = []

    if "P/VP" not in ausentes and p_vp > c["p_vp_caro"]:
        alertas.append(f"P/VP acima de {c['p_vp_caro']}")
    if "vacância" not in ausentes and vacancia > c["vacancia_maxima"]:
        alertas.append(f"vacância física acima de {c['vacancia_maxima']}%")
    if "alavancagem" not in ausentes and alavancagem > c["alavancagem_maxima"]:
        alertas.append(f"alavancagem acima de {c['alavancagem_maxima']}%")

    if alertas:
        return "caro/arriscado", "; ".join(alertas)
    if ausentes:
        return "não disponível", "faltam dados: " + ", ".join(ausentes)
    if p_vp <= c["p_vp_atrativo"] and dy >= c["dy_minimo"]:
        return "atrativo", "P/VP e DY dentro dos critérios, sem alertas"
    return "neutro", "sem alertas, mas P/VP ou DY fora do critério de atratividade"


def gerar():
    indicadores = pd.read_csv("data/processed/indicadores.csv", encoding="utf-8-sig")
    precos = pd.read_csv("data/processed/precos.csv", encoding="utf-8-sig")

    with open("config/criterios.yaml", encoding="utf-8") as arquivo:
        criterios = yaml.safe_load(arquivo)

    indicadores["ticker"] = indicadores["relatorio"].str.split("_").str[0]
    pasta = Path("data/processed/relatorios")
    pasta.mkdir(parents=True, exist_ok=True)

    for ticker, grupo in indicadores.groupby("ticker"):
        grupo = grupo.sort_values("relatorio")
        cotacoes = precos[precos["ticker"] == ticker]

        if len(grupo) < 2 or cotacoes.empty:
            print(f"{ticker}: faltam dois relatórios ou a cotação")
            continue

        anterior, atual = grupo.iloc[-2], grupo.iloc[-1]
        preco = cotacoes.iloc[0]

        conclusao, motivo = concluir(
            preco.get("p_vp_atual"),
            preco.get("dy_anualizado"),
            atual.get("vacancia_fisica"),
            atual.get("alavancagem"),
            criterios
        )

        linhas = [
            f"# {ticker}: {atual['relatorio']}",
            "",
            f"**Conclusão: {conclusao}** ({motivo})",
            "",
            "Apoio à decisão, não é recomendação de investimento.",
            "",
            "## Fatos dos relatórios",
            "",
            f"| Indicador | {anterior['relatorio']} | {atual['relatorio']} | Situação | Página (atual) |",
            "|---|---|---|---|---|",
        ]
        piorou = []

        for campo, sentido in SENTIDO.items():
            a, b = anterior.get(campo), atual.get(campo)
            situacao = classificar(a, b, sentido)
            pagina = atual.get(f"{campo}_pagina")
            pagina = int(pagina) if pd.notna(pagina) else "não disponível"
            linhas.append(f"| {campo} | {fmt(a)} | {fmt(b)} | {situacao} | {pagina} |")

            if situacao == "piorou":
                piorou.append(campo)

        linhas += [
            "| inadimplencia | não disponível | não disponível | não disponível | não disponível |",
            "",
            "## Preço",
            "",
            f"- Cotação: R$ {fmt(preco['cotacao'])} ({preco['fonte']}, {preco['data_cotacao']})",
            f"- Faixa em 1 ano: mínima {fmt(preco['minima_1a'])}, média {fmt(preco['media_1a'])}, máxima {fmt(preco['maxima_1a'])}",
            f"- P/VP atual (calculado): {fmt(preco.get('p_vp_atual'))}",
            f"- DY anualizado (último dividendo x 12): {fmt(preco.get('dy_anualizado'))}%",
            "- Comparação com fundos do mesmo segmento: não disponível",
            "",
            "## Comentários do gestor (opinião)",
            "",
        ]

        texto = Path(
            f"data/processed/texts/{atual['relatorio']}.txt"
        ).read_text(encoding="utf-8")

        trecho, paginas = extrair_comentarios(
            texto,
            criterios["titulos_comentarios"]
        )

        if trecho:
            linhas.append(
                f"Trecho do relatório {atual['relatorio']}, "
                f"página(s) {', '.join(map(str, paginas))}:"
            )
            linhas.append("")
            linhas += [f"> {linha}  " for linha in trecho.splitlines()]
        else:
            linhas.append("não disponível")

        resumo = Path(f"data/processed/comentarios/{atual['relatorio']}.md")

        if resumo.exists():
            linhas += ["", "### Resumo", "", resumo.read_text(encoding="utf-8")]

        linhas += [
            "",
            "## Pontos de atenção (interpretação automática)",
            "",
            f"- Indicadores que pioraram: {', '.join(piorou) or 'nenhum dos extraídos'}",
            "- O VP vem do último relatório e pode estar defasado em relação à cotação.",
        ]

        saida = pasta / f"{ticker}.md"
        saida.write_text("\n".join(linhas), encoding="utf-8")
        print(saida)


if __name__ == "__main__":
    gerar()
