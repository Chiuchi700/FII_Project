from __future__ import annotations

import json
from pathlib import Path

from src.chunking.chunker import Chunk
from src.processing.metadata import DocumentMetadata


class ChunkExporter:
    """
    Responsável por salvar os chunks gerados
    para utilização futura em IA, Embeddings
    e RAG.
    """

    def __init__(
        self,
        processed_folder: str | Path = "data/processed"
    ):

        self.processed_folder = Path(
            processed_folder
        )

        self.chunks_folder = (
            self.processed_folder
            / "chunks"
        )

        self.chunks_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def export(
        self,
        chunks: list[Chunk],
        metadata: DocumentMetadata
    ) -> Path:

        file_name = (
            f"{metadata.ticker}_"
            f"{metadata.reference_year}_"
            f"{metadata.reference_month:02d}"
            "_chunks.json"
        )

        output_file = (
            self.chunks_folder
            / file_name
        )

        payload = {
            "ticker": metadata.ticker,
            "reference_year": metadata.reference_year,
            "reference_month": metadata.reference_month,
            "total_chunks": len(chunks),
            "chunks": [
                chunk.to_dict()
                for chunk in chunks
            ]
        }

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                payload,
                file,
                ensure_ascii=False,
                indent=4
            )

        return output_file