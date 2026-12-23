import re
from pathlib import Path

import pandas as pd

NUM = r"([\d.]*\d(?:,\d+)?)"

PADROES = {
    ("dividendo_por_cota",): rf"rendimentos do mês foi de R\$ ?{NUM}/cota",
    ("dy_mercado", "dy_patrimonial"): rf"Yield \(patrimonial\)\*? {NUM}% a\.a\. {NUM}%",
    ("vp_por_cota",): rf"Cota Patrimonial\*? R\$ ?{NUM} \w+ R\$ ?{NUM_IGNORAR}" if False else rf"Cota Patrimonial\*? R\$ ?[\d.,]+ \w+ R\$ ?{NUM}",
    ("p_vp", "liquidez_milhoes"): rf"P/VP\*? ADTV\*? {NUM}x R\$ ?{NUM}",
    ("vacancia_fisica", "vacancia_financeira"): rf"Vacância Financeira\*? {NUM}% {NUM}%",
    ("alavancagem",): rf"{NUM}% de alavancagem financeira",
    ("resultado_por_cota",): rf"resultado de R\$ ?{NUM}/cota",
}


def extrair(texto):
    partes = re.split(r"\[PÁGINA (\d+)\]", texto)
    dados = {}

    for pagina, conteudo in zip(partes[1::2], partes[2::2]):
        conteudo = " ".join(conteudo.split())

        for campos, padrao in PADROES.items():
            achado = re.search(padrao, conteudo)

            if achado and campos[0] not in dados:
                for campo, valor in zip(campos, achado.groups()):
                    dados[campo] = float(valor.replace(".", "").replace(",", "."))
                    dados[f"{campo}_pagina"] = int(pagina)

    return dados


if __name__ == "__main__":
    linhas = [
        {"relatorio": arquivo.stem, **extrair(arquivo.read_text(encoding="utf-8"))}
        for arquivo in sorted(Path("data/processed/texts").glob("*.txt"))
    ]

    resultado = pd.DataFrame(linhas)
    resultado.to_csv("data/processed/indicadores.csv", index=False, encoding="utf-8-sig")
    print(resultado.set_index("relatorio").T.fillna("não disponível"))
