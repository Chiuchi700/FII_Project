from datetime import datetime, timedelta


def get_period(dias=100):
    """Retorna data inicial e final no formato da B3 (YYYY-MM-DD)."""
    data_final = datetime.today()
    data_inicial = data_final - timedelta(days=dias)

    return (
        data_inicial.strftime("%Y-%m-%d"),
        data_final.strftime("%Y-%m-%d"),
    )