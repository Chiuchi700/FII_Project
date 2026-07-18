from __future__ import annotations

import json
from pathlib import Path

from src.processing.metadata import DocumentMetadata


class Exporter:
    """
    Responsável por persistir os artefatos
    gerados pelo processamento.
    """

    def __init__(
        self,
        processed_folder: str | Path = "data/processed"
    ):

        self.processed_folder = Path(
            processed_folder
        )

        self.texts_folder = (
            self.processed_folder
            / "texts"
        )

        self.metadata_folder = (
            self.processed_folder
            / "metadata"
        )

        self.texts_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        self.metadata_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def export(
        self,
        text: str,
        metadata: DocumentMetadata
    ) -> None:

        file_stem = (
            f"{metadata.ticker}_"
            f"{metadata.reference_year}_"
            f"{metadata.reference_month:02d}"
        )

        self._save_text(
            text=text,
            file_name=f"{file_stem}.txt"
        )

        self._save_metadata(
            metadata=metadata,
            file_name=f"{file_stem}.json"
        )

        print(
            f"✓ Arquivos exportados: "
            f"{file_stem}"
        )

    def _save_text(
        self,
        text: str,
        file_name: str
    ) -> None:

        output_file = (
            self.texts_folder
            / file_name
        )

        output_file.write_text(
            text,
            encoding="utf-8"
        )

    def _save_metadata(
        self,
        metadata: DocumentMetadata,
        file_name: str
    ) -> None:

        output_file = (
            self.metadata_folder
            / file_name
        )

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                metadata.to_dict(),
                file,
                ensure_ascii=False,
                indent=4
            )