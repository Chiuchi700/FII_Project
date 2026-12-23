from pathlib import Path

import pandas as pd
import yaml

from src.ingestion.pdf_downloader import baixar_pdf
from src.ingestion.report_catalog import buscar_relatorios_fii
from src.utils.date_utils import get_period
from src.ingestion.competencia import identificar_competencia


def run_download_pipeline():

    data_inicial, data_final = get_period()

    with open("config/fiis.yaml", encoding="utf-8") as arquivo:
        fiis = yaml.safe_load(arquivo)["fiis"]

    catalogo = []

    for fii in fiis:
        print(f"\nBuscando {fii}")
        df = buscar_relatorios_fii(fii, data_inicial, data_final)

        if not df.empty:
            catalogo.append(df)

    if not catalogo:
        print("Nenhum relatório encontrado.")
        return

    catalogo = pd.concat(catalogo, ignore_index=True)
    catalogo = catalogo.sort_values("data_publicacao")

    print(f"\n{len(catalogo)} PDFs encontrados.\n")

    linhas = []

    for _, row in catalogo.iterrows():
        temporario = Path("data/raw/tmp") / f"{row['ticker']}_{row['id_documento']}.pdf"

        try:
            baixar_pdf(row["pdf_url"], temporario)
            competencia, origem = identificar_competencia(
                temporario, row["data_publicacao"]
            )
            destino = Path("data/raw/pdfs") / competencia / f"{row['ticker']}.pdf"
            destino.parent.mkdir(parents=True, exist_ok=True)
            # em caso de reapresentação, a versão mais nova sobrescreve
            temporario.replace(destino)
        except Exception as erro:
            print(f"✘ {row['ticker']}: {erro}")
            continue

        linhas.append({
            **row.to_dict(),
            "competencia": competencia,
            "competencia_origem": origem,
            "pdf_path": destino.as_posix()
        })

    if not linhas:
        print("Nenhum PDF baixado.")
        return

    resultado = pd.DataFrame(linhas).drop_duplicates(
        subset=["ticker", "competencia"], keep="last"
    )

    Path("data/metadata").mkdir(parents=True, exist_ok=True)
    resultado.to_csv("data/metadata/reports.csv", index=False, encoding="utf-8-sig")
