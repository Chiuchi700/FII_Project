from src.processing.processor import Processor


def run_processing_pipeline():

    print(
        "\n========== PROCESSAMENTO ==========\n"
    )

    processor = Processor()

    processor.process_all()

    print(
        "\n========== FIM PROCESSAMENTO ==========\n"
    )