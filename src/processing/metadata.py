from __future__ import annotations

import hashlib
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path

from src.processing.cleaner import CleaningStats
from src.processing.pdf_reader import PDFDocument


@dataclass
class DocumentMetadata:
    """
    Metadados do documento processado.
    """

    file_name: str
    file_path: str

    ticker: str

    reference_year: int
    reference_month: int

    processed_at: str

    total_pages: int
    pages_with_text: int
    ocr_pages: int

    characters_before_cleaning: int
    characters_after_cleaning: int
    removed_characters: int
    cleaning_reduction_percent: float

    file_size_bytes: int

    sha256: str

    document_type: str

    language: str = "pt-BR"

    def to_dict(self):
        return asdict(self)


class MetadataExtractor:
    """
    Responsável por gerar os metadados
    do documento processado.
    """

    DOCUMENT_TYPE = "Relatório Gerencial"

    def extract(
        self,
        document: PDFDocument,
        stats: CleaningStats
    ) -> DocumentMetadata:

        pdf_path = document.file_path

        ticker = pdf_path.stem.upper()

        year, month = self._extract_reference_date(
            pdf_path
        )

        metadata = DocumentMetadata(
            file_name=pdf_path.name,
            file_path=str(pdf_path),
            ticker=ticker,
            reference_year=year,
            reference_month=month,
            processed_at=datetime.now().isoformat(),
            total_pages=document.total_pages,
            pages_with_text=stats.pages_with_text,
            ocr_pages=(
                stats.total_pages
                - stats.pages_with_text
            ),
            characters_before_cleaning=stats.original_characters,
            characters_after_cleaning=stats.cleaned_characters,
            removed_characters=stats.removed_characters,
            cleaning_reduction_percent=stats.reduction_percent,
            file_size_bytes=pdf_path.stat().st_size,
            sha256=self._calculate_sha256(pdf_path),
            document_type=self.DOCUMENT_TYPE
        )

        return metadata

    @staticmethod
    def _calculate_sha256(
        pdf_path: Path
    ) -> str:

        sha = hashlib.sha256()

        with open(pdf_path, "rb") as file:
            while True:
                chunk = file.read(8192)
                if not chunk:
                    break
                sha.update(chunk)

        return sha.hexdigest()

    @staticmethod
    def _extract_reference_date(
        pdf_path: Path
    ) -> tuple[int, int]:
        """
        Espera estrutura:
        data/raw/pdfs/2026-06/BTHF.pdf
        """

        folder = pdf_path.parent.name

        try:
            year, month = folder.split("-")
            return int(year), int(month)
        except Exception:
            return 0, 0