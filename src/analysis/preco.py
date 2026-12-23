from datetime import datetime

import pandas as pd

from src.clients.http_client import create_session

URL = "https://query1.finance.yahoo.com/v8/finance/chart/{}"


def buscar_cotacao(ticker):
    response = create_session().get(
        URL.format(f"{ticker}11.SA"),
        params={"range": "1y", "interval": "1d"},
        timeout=30
    )
    response.raise_for_status()

    resultado = response.json()["chart"]["result"][0]
    meta = resultado["meta"]
    fechamentos = [
        p for p in resultado["indicators"]["quote"][0]["close"] if p is not None
    ]
    data = datetime.fromtimestamp(meta["regularMarketTime"])

    return {
        "ticker": ticker,
        "cotacao": meta["regularMarketPrice"],
        "data_cotacao": data.strftime("%Y-%m-%d %H:%M"),
        "minima_1a": min(fechamentos),
        "media_1a": sum(fechamentos) / len(fechamentos),
        "maxima_1a": max(fechamentos),
        "fonte": "Yahoo Finance",
    }


def analisar_precos():
    dados = pd.read_csv("data/processed/indicadores.csv", encoding="utf-8-sig")
    dados["ticker"] = dados["relatorio"].str.split("_").str[0]
    linhas = []

    for ticker, grupo in dados.groupby("ticker"):
        ultimo = grupo.sort_values("relatorio").iloc[-1]

        try:
            linha = buscar_cotacao(ticker)
        except Exception as erro:
            print(f"✘ {ticker}: {erro}")
            continue

        vp = ultimo.get("vp_por_cota")
        dividendo = ultimo.get("dividendo_por_cota")
        cotacao = linha["cotacao"]

        linha["relatorio_base"] = ultimo["relatorio"]
        linha["p_vp_atual"] = round(cotacao / vp, 2) if pd.notna(vp) else None
        linha["dy_anualizado"] = (
            round(dividendo * 12 / cotacao * 100, 2)
            if pd.notna(dividendo) else None
        )
        linhas.append(linha)

    if not linhas:
        return

    resultado = pd.DataFrame(linhas)
    resultado.to_csv("data/processed/precos.csv", index=False, encoding="utf-8-sig")
    print(resultado.set_index("ticker").T)


if __name__ == "__main__":
    analisar_precos()