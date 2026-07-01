from datetime import datetime, timedelta


def get_last_30_days():
    """
    Retorna a data inicial e final no formato
    esperado pela API da B3 (YYYY-MM-DD).
    """

    data_final = datetime.today()
    data_inicial = data_final - timedelta(days=30)

    return (
        data_inicial.strftime("%Y-%m-%d"),
        data_final.strftime("%Y-%m-%d"),
    )