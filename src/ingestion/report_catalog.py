import unicodedata

import pandas as pd

from src.clients.b3_client import B3Client
from src.ingestion.pdf_link_extractor import extrair_id_documento

MAX_RELATORIOS = 3  # folga para o caso de haver reapresentação


def _normalizar(texto):
    sem_acentos = unicodedata.normalize("NFKD", texto)
    return sem_acentos.encode("ascii", "ignore").decode().lower()


def buscar_relatorios_fii(fii, data_inicial, data_final):

    client = B3Client()

    noticias = client.buscar_noticias(
        palavra=fii,
        data_inicial=data_inicial,
        data_final=data_final
    )

    resultados = []

    for noticia in noticias:
        msg = noticia["NwsMsg"]

        if "relatorio gerencial" not in _normalizar(msg["headline"]):
            continue

        resultados.append({
            "ticker": fii,
            "titulo": msg["headline"],
            "id_noticia": msg["id"],
            "data_publicacao": msg["dateTime"]
        })

    df = pd.DataFrame(resultados)

    if df.empty:
        return df

    df["data_publicacao"] = pd.to_datetime(df["data_publicacao"])

    df = (
        df
        .sort_values("data_publicacao", ascending=False)
        .drop_duplicates(subset=["id_noticia"])
        .head(MAX_RELATORIOS)
        .reset_index(drop=True)
    )

    ids_documento = []

    for _, row in df.iterrows():
        html = client.detalhar_noticia(
            id_noticia=row["id_noticia"],
            data_noticia=row["data_publicacao"].strftime("%Y-%m-%d %H:%M:%S")
        )
        ids_documento.append(extrair_id_documento(html))

    df["id_documento"] = ids_documento
    df = df.dropna(subset=["id_documento"]).drop_duplicates(subset=["id_documento"])
    df["pdf_url"] = (
        "https://fnet.bmfbovespa.com.br/fnet/publico/exibirDocumento?id="
        + df["id_documento"]
    )

    return df.reset_index(drop=True)
