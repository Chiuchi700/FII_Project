from __future__ import annotations

from dataclasses import dataclass
from typing import List

from src.processing.metadata import DocumentMetadata


@dataclass
class Chunk:
    """
    Representa um chunk do documento.
    """
    chunk_id: int
    ticker: str
    reference_year: int
    reference_month: int
    content: str
    start_char: int
    end_char: int
    total_characters: int

    def to_dict(self):
        return {
            "chunk_id": self.chunk_id,
            "ticker": self.ticker,
            "reference_year": self.reference_year,
            "reference_month": self.reference_month,
            "content": self.content,
            "start_char": self.start_char,
            "end_char": self.end_char,
            "total_characters": self.total_characters,
        }


class Chunker:
    """
    Responsável por dividir documentos
    em partes menores para IA e RAG.
    """

    def __init__(
        self,
        chunk_size: int = 1000,
        overlap: int = 200
    ):

        if overlap >= chunk_size:

            raise ValueError(
                "overlap deve ser menor que chunk_size"
            )

        self.chunk_size = chunk_size

        self.overlap = overlap

    def create_chunks(
        self,
        text: str,
        metadata: DocumentMetadata
    ) -> List[Chunk]:

        if not text.strip():
            return []

        chunks = []
        start = 0
        chunk_id = 1
        text_length = len(text)

        while start < text_length:
            end = min(
                start + self.chunk_size,
                text_length
            )

            content = text[start:end]

            chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    ticker=metadata.ticker,
                    reference_year=metadata.reference_year,
                    reference_month=metadata.reference_month,
                    content=content,
                    start_char=start,
                    end_char=end,
                    total_characters=len(content)
                )
            )

            start += (
                self.chunk_size
                - self.overlap
            )

            chunk_id += 1

        return chunks