from pathlib import Path

import pandas as pd
import yaml

from src.ingestion.report_catalog import buscar_relatorios_fii
from src.ingestion.pdf_downloader import baixar_pdf
from src.utils.date_utils import get_last_30_days
from src.utils.path_utils import obter_pasta_relatorio


def main():

    data_inicial, data_final = get_last_30_days()

    with open(
        "config/fiis.yaml",
        encoding="utf-8"
    ) as arquivo:

        fiis = yaml.safe_load(
            arquivo
        )["fiis"]

    catalogo = []

    for fii in fiis:

        print(f"\nBuscando {fii}")

        df = buscar_relatorios_fii(
            fii,
            data_inicial,
            data_final
        )

        if not df.empty:
            catalogo.append(df)

    if not catalogo:
        print("Nenhum relatório encontrado.")
        return

    catalogo = pd.concat(
        catalogo,
        ignore_index=True
    )

    catalogo["data_publicacao"] = pd.to_datetime(
        catalogo["data_publicacao"]
    )

    catalogo = catalogo.sort_values(
        "data_publicacao",
        ascending=False
    )

    Path("data/metadata").mkdir(
        parents=True,
        exist_ok=True
    )

    catalogo = (
        catalogo
        .sort_values("data_publicacao")
        .drop_duplicates(
            subset=["ticker"],
            keep="last"
        )
        .reset_index(drop=True)
    )

    catalogo.to_csv(
        "data/metadata/reports.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print(f"\n{len(catalogo)} PDFs encontrados.\n")

    for _, row in catalogo.iterrows():

        pasta = obter_pasta_relatorio(
            row["data_publicacao"]
        )

        caminho = (
            pasta
            / f"{row['ticker']}.pdf"
        )

        baixar_pdf(
            row["pdf_url"],
            caminho
        )

if __name__ == "__main__":
    main()
