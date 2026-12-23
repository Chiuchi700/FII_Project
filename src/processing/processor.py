from __future__ import annotations

from pathlib import Path

from src.processing.cleaner import Cleaner
from src.processing.exporter import Exporter
from src.processing.metadata import MetadataExtractor
from src.processing.pdf_reader import PDFReader
from src.chunking.chunker import Chunker
from src.chunking.chunk_exporter import ChunkExporter


class Processor:
    """
    Responsável por orquestrar o pipeline de processamento.

    Fluxo atual:
        1. Localiza os PDFs
        2. Lê o documento
        3. Limpa o texto
        4. Extrai os metadados
        5. Exibe um resumo do processamento

    Futuramente:
        6. Exporta TXT/JSON
        7. OCR
        8. Chunking
        9. IA
    """

    def __init__(
        self,
        raw_folder: str | Path = "data/raw/pdfs"
    ):

        self.raw_folder = Path(raw_folder)

        self.reader = PDFReader()
        self.cleaner = Cleaner()
        self.metadata_extractor = MetadataExtractor()
        self.exporter = Exporter()
        self.chunker = Chunker()
        self.chunk_exporter = ChunkExporter()

    def process_all(self) -> None:
        """
        Processa todos os PDFs encontrados na pasta raw.
        """

        pdfs = self._find_pdfs()

        if not pdfs:
            print("\nNenhum PDF encontrado.\n")
            return

        print(f"\n{len(pdfs)} PDF(s) encontrado(s).\n")

        for pdf in pdfs:

            print("=" * 100)
            print(f"Arquivo.............: {pdf.name}")
            print(f"Pasta...............: {pdf.parent.name}")

            try:

                # ---------------------------------------------------------
                # 1 - Leitura do PDF
                # ---------------------------------------------------------
                document = self.reader.read(pdf)

                # ---------------------------------------------------------
                # 2 - Limpeza do texto
                # ---------------------------------------------------------
                document, stats = self.cleaner.clean_document(
                    document
                )

                # ---------------------------------------------------------
                # 3 - Texto consolidado
                # ---------------------------------------------------------
                full_text = self.reader.get_full_text(
                    document
                )

                scanned_pages = self.reader.pages_without_text(
                    document
                )

                # ---------------------------------------------------------
                # 4 - Metadados
                # ---------------------------------------------------------
                metadata = self.metadata_extractor.extract(
                    document=document,
                    stats=stats
                )

                self.exporter.export(
                    text=full_text,
                    metadata=metadata
                )

                chunks = self.chunker.create_chunks(
                    document=document,
                    metadata=metadata
                )

                chunk_file = self.chunk_exporter.export(
                    chunks=chunks,
                    metadata=metadata
                )

                print()
                print(
                    f"Chunks gerados......: {len(chunks)}"
                )

                print(
                    f"Arquivo chunks......: {chunk_file.name}"
                )

                # ---------------------------------------------------------
                # Resumo do processamento
                # ---------------------------------------------------------

                print()
                print("INFORMAÇÕES DO DOCUMENTO")
                print("-" * 100)

                print(f"Ticker..............: {metadata.ticker}")
                print(
                    f"Competência.........: {metadata.reference_year}-{metadata.reference_month:02d}"
                )
                print(f"Tipo................: {metadata.document_type}")
                print(f"Páginas.............: {metadata.total_pages}")
                print(f"Páginas com texto...: {metadata.pages_with_text}")
                print(f"Páginas OCR.........: {metadata.ocr_pages}")

                print()

                print("ESTATÍSTICAS DA LIMPEZA")
                print("-" * 100)

                print(
                    f"Caracteres antes....: {metadata.characters_before_cleaning:,}"
                )

                print(
                    f"Caracteres depois...: {metadata.characters_after_cleaning:,}"
                )

                print(
                    f"Removidos...........: {metadata.removed_characters:,}"
                )

                print(
                    f"Redução.............: {metadata.cleaning_reduction_percent}%"
                )

                print()

                print("INFORMAÇÕES DO ARQUIVO")
                print("-" * 100)

                print(
                    f"Tamanho.............: {metadata.file_size_bytes:,} bytes"
                )

                print(
                    f"SHA-256.............: {metadata.sha256}"
                )

                print(
                    f"Processado em.......: {metadata.processed_at}"
                )

                print()

                # print("PRÉVIA DO TEXTO")
                # print("-" * 100)

                # preview = full_text[:1000]

                # print(preview)

                # if len(full_text) > 1000:
                #     print("\n... texto truncado ...")

            except Exception as error:

                print(f"\nErro ao processar '{pdf.name}'")
                print(error)

            print("=" * 100)
            print()

    def _find_pdfs(self) -> list[Path]:
        """
        Procura recursivamente todos os PDFs
        dentro da pasta data/raw/pdfs.
        """

        if not self.raw_folder.exists():
            return []

        return sorted(
            self.raw_folder.rglob("*.pdf")
        )
