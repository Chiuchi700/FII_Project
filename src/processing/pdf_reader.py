from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List

import pymupdf as fitz


@dataclass
class PDFPage:
    """
    Representa uma página extraída do PDF.
    """

    page_number: int
    text: str
    has_text: bool


@dataclass
class PDFDocument:
    """
    Representa um PDF processado.
    """

    file_path: Path
    total_pages: int
    pages: List[PDFPage]


class PDFReader:
    """
    Responsável pela leitura de arquivos PDF.

    Atualmente utiliza PyMuPDF para extração de texto.

    Futuramente poderá integrar OCR automaticamente para páginas
    que não possuírem texto.
    """

    def read(self, pdf_path: str | Path) -> PDFDocument:
        """
        Lê um PDF e retorna seu conteúdo estruturado.

        Parameters
        ----------
        pdf_path : str | Path

        Returns
        -------
        PDFDocument
        """

        pdf_path = Path(pdf_path)

        if not pdf_path.exists():
            raise FileNotFoundError(
                f"Arquivo não encontrado: {pdf_path}"
            )

        pages: List[PDFPage] = []

        try:

            with fitz.open(pdf_path) as document:

                for index, page in enumerate(document):

                    text = page.get_text("text")

                    if text is None:
                        text = ""

                    text = text.strip()

                    pages.append(
                        PDFPage(
                            page_number=index + 1,
                            text=text,
                            has_text=bool(text)
                        )
                    )

                return PDFDocument(
                    file_path=pdf_path,
                    total_pages=len(document),
                    pages=pages
                )

        except Exception as error:

            raise RuntimeError(
                f"Erro ao ler PDF '{pdf_path.name}': {error}"
            ) from error

    @staticmethod
    def get_full_text(document: PDFDocument) -> str:
        """
        Concatena todas as páginas em um único texto.
        """

        return "\n\n".join(
            f"[PÁGINA {page.page_number}]\n{page.text}"
            for page in document.pages
            if page.text
        )

    @staticmethod
    def pages_without_text(document: PDFDocument) -> List[int]:
        """
        Retorna uma lista contendo os números das páginas
        que não possuem texto.

        Essas páginas poderão passar por OCR futuramente.
        """

        return [
            page.page_number
            for page in document.pages
            if not page.has_text
        ]

    @staticmethod
    def has_scanned_pages(document: PDFDocument) -> bool:
        """
        Indica se o PDF possui páginas sem texto.
        """

        return any(
            not page.has_text
            for page in document.pages
        )
