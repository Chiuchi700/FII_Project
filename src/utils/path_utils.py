from pathlib import Path
from datetime import datetime

import pandas as pd


def obter_pasta_relatorio(data_publicacao) -> Path:
    """
    Recebe:
        - str
        - datetime
        - pandas.Timestamp

    Retorna:
        data/raw/pdfs/YYYY-MM
    """

    if isinstance(data_publicacao, str):
        data = datetime.strptime(
            data_publicacao,
            "%Y-%m-%d %H:%M:%S"
        )

    elif isinstance(data_publicacao, pd.Timestamp):
        data = data_publicacao.to_pydatetime()

    elif isinstance(data_publicacao, datetime):
        data = data_publicacao

    else:
        raise TypeError(
            f"Tipo não suportado: {type(data_publicacao)}"
        )

    pasta = (
        Path("data")
        / "raw"
        / "pdfs"
        / data.strftime("%Y-%m")
    )

    pasta.mkdir(
        parents=True,
        exist_ok=True
    )

    return pasta
