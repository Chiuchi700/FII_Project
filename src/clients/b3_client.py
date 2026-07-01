# src/clients/b3_client.py
import requests
from src.clients.http_client import create_session


class B3Client:

    def __init__(self):
        self.session = create_session()

    BASE_URL = (
        "https://sistemasweb.b3.com.br/PlantaoNoticias/Noticias"
    )

    def buscar_noticias(self, palavra, data_inicial, data_final):
        params = {
            "agencia": 18,
            "palavra": palavra,
            "dataInicial": data_inicial,
            "dataFinal": data_final
        }

        response = self.session.get(
            f"{self.BASE_URL}/ListarTitulosNoticias",
            params=params,
            timeout=30
        )
        
        response.raise_for_status()

        return response.json()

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

        response = requests.get(
            f"{self.BASE_URL}/Detail",
            params=params,
            timeout=30
        )

        print(response.url)

        response.raise_for_status()

        return response.text