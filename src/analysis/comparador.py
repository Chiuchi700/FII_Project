import pandas as pd

# 1 = subir é bom, -1 = subir é ruim, 0 = depende do contexto
SENTIDO = {
    "dividendo_por_cota": 1,
    "resultado_por_cota": 1,
    "dy_patrimonial": 1,
    "dy_mercado": 0,
    "p_vp": 0,
    "vp_por_cota": 1,
    "vacancia_fisica": -1,
    "vacancia_financeira": -1,
    "alavancagem": -1,
    "liquidez_milhoes": 1,
}


def classificar(anterior, atual, sentido):
    if pd.isna(anterior) or pd.isna(atual):
        return "não disponível"
    if atual == anterior:
        return "estável"
    if sentido == 0:
        return "subiu" if atual > anterior else "caiu"
    return "melhorou" if (atual - anterior) * sentido > 0 else "piorou"


def comparar():
    dados = pd.read_csv("data/processed/indicadores.csv", encoding="utf-8-sig")
    dados["ticker"] = dados["relatorio"].str.split("_").str[0]

    for ticker, grupo in dados.groupby("ticker"):
        grupo = grupo.sort_values("relatorio")

        if len(grupo) < 2:
            print(f"{ticker}: é preciso ter pelo menos dois relatórios")
            continue

        anterior, atual = grupo.iloc[-2], grupo.iloc[-1]
        print(f"\n{anterior['relatorio']} -> {atual['relatorio']}")

        for campo, sentido in SENTIDO.items():
            a, b = anterior.get(campo), atual.get(campo)
            print(f"{campo:22} {a!s:>10} {b!s:>10}  {classificar(a, b, sentido)}")


if __name__ == "__main__":
    comparar()