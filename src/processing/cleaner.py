from __future__ import annotations

import re
from dataclasses import dataclass

from src.processing.pdf_reader import PDFDocument, PDFPage


@dataclass
class CleaningStats:
    """
    Estatísticas geradas durante a limpeza do documento.
    """
    original_characters: int
    cleaned_characters: int
    removed_characters: int
    reduction_percent: float
    total_pages: int
    pages_with_text: int


class Cleaner:
    """
    Responsável pela limpeza do texto extraído do PDF.
    """
    INVISIBLE_CHARACTERS = [
        "\ufeff",
        "\u200b",
        "\u200c",
        "\u200d",
        "\xa0",
    ]

    def clean_document(
        self,
        document: PDFDocument,
    ) -> tuple[PDFDocument, CleaningStats]:
        """
        Limpa todas as páginas do documento
        e retorna estatísticas da limpeza.
        """
        original_characters = 0
        cleaned_characters = 0
        pages_with_text = 0

        cleaned_pages = []

        for page in document.pages:
            original_characters += len(page.text)
            cleaned_text = self.clean_text(page.text)
            cleaned_characters += len(cleaned_text)

            if cleaned_text:
                pages_with_text += 1

            cleaned_pages.append(
                PDFPage(
                    page_number=page.page_number,
                    text=cleaned_text,
                    has_text=bool(cleaned_text)
                )
            )

        document.pages = cleaned_pages

        removed = original_characters - cleaned_characters

        reduction = 0.0

        if original_characters > 0:
            reduction = (
                removed
                / original_characters
            ) * 100

        stats = CleaningStats(
            original_characters=original_characters,
            cleaned_characters=cleaned_characters,
            removed_characters=removed,
            reduction_percent=round(
                reduction,
                2
            ),
            total_pages=document.total_pages,
            pages_with_text=pages_with_text
        )

        return document, stats

    def clean_text(self, text: str) -> str:
        if not text:
            return ""

        for character in self.INVISIBLE_CHARACTERS:
            text = text.replace(character, " ")

        text = text.replace("\t", " ")

        text = re.sub(
            r"[ ]{2,}",
            " ",
            text
        )

        text = re.sub(
            r"\n{3,}",
            "\n\n",
            text
        )

        text = "\n".join(
            line.strip()
            for line in text.splitlines()
        )

        return text.strip()
