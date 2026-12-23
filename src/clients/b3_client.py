# src/clients/b3_client.py
from src.clients.http_client import create_session
from datetime import date, timedelta


class B3Client:

    def __init__(self):
        self.session = create_session()

    BASE_URL = (
        "https://sistemasweb.b3.com.br/PlantaoNoticias/Noticias"
    )

    def buscar_noticias(self, palavra, data_inicial, data_final):

        inicio = date.fromisoformat(data_inicial)
        fim = date.fromisoformat(data_final)
        noticias = []

        while inicio <= fim:
            fim_bloco = min(inicio + timedelta(days=29), fim)

            response = self.session.get(
                f"{self.BASE_URL}/ListarTitulosNoticias",
                params={
                    "agencia": 18,
                    "palavra": palavra,
                    "dataInicial": inicio.isoformat(),
                    "dataFinal": fim_bloco.isoformat()
                },
                timeout=30
            )
            response.raise_for_status()

            try:
                noticias.extend(response.json())
            except ValueError:
                raise RuntimeError(
                    f"B3 não retornou JSON ({inicio} a {fim_bloco}): "
                    f"{response.text[:200]!r}"
                )

            inicio = fim_bloco + timedelta(days=1)

        return noticias

    def detalhar_noticia(
        self,
        id_noticia,
        data_noticia
    ):

        params = {
            "idNoticia": id_noticia,
            "agencia": 18,
            "dataNoticia": data_noticia
        }

        response = self.session.get(
            f"{self.BASE_URL}/Detail",
            params=params,
            timeout=30
        )

        response.raise_for_status()

        return response.text