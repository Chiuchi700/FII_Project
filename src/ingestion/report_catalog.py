import pandas as pd

from src.clients.b3_client import B3Client
from src.ingestion.pdf_link_extractor import extrair_id_documento


def buscar_relatorios_fii(
    fii,
    data_inicial,
    data_final
):

    client = B3Client()

    noticias = client.buscar_noticias(
        palavra=fii,
        data_inicial=data_inicial,
        data_final=data_final
    )

    # ------------------------------------------------------------------
    # Etapa 1 - Monta apenas os metadados das notícias
    # ------------------------------------------------------------------
    resultados = []

    for noticia in noticias:

        msg = noticia["NwsMsg"]
        titulo = msg["headline"]

        if "relatorio gerencial" not in titulo.lower():
            continue

        resultados.append({
            "ticker": fii,
            "titulo": titulo,
            "id_noticia": msg["id"],
            "data_publicacao": msg["dateTime"]
        })

    df = pd.DataFrame(resultados)

    if df.empty:
        return df

    # ------------------------------------------------------------------
    # Etapa 2 - Mantém apenas a notícia mais recente
    # ------------------------------------------------------------------
    df["data_publicacao"] = pd.to_datetime(df["data_publicacao"])

    df = (
        df
        .sort_values("data_publicacao", ascending=False)
        .drop_duplicates(
            subset=["ticker"],
            keep="first"
        )
        .reset_index(drop=True)
    )

    # ------------------------------------------------------------------
    # Etapa 3 - Busca o HTML apenas da notícia mais recente
    # ------------------------------------------------------------------
    pdf_urls = []
    ids_documento = []

    for _, row in df.iterrows():

        html = client.detalhar_noticia(
            id_noticia=row["id_noticia"],
            data_noticia=row["data_publicacao"].strftime("%Y-%m-%d %H:%M:%S")
        )

        id_documento = extrair_id_documento(html)

        if id_documento is None:
            pdf_urls.append(None)
            ids_documento.append(None)
            continue

        ids_documento.append(id_documento)

        pdf_urls.append(
            "https://fnet.bmfbovespa.com.br/"
            f"fnet/publico/exibirDocumento?id={id_documento}"
        )

    df["id_documento"] = ids_documento
    df["pdf_url"] = pdf_urls

    # Remove linhas cujo documento não foi encontrado
    df = df.dropna(subset=["id_documento"]).reset_index(drop=True)

    return df
