import argparse

from src.pipelines.download_pipeline import run_download_pipeline
from src.pipelines.processing_pipeline import run_processing_pipeline


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "pipeline",
        choices=[
            "download",
            "process",
            "all"
        ]
    )

    args = parser.parse_args()

    if args.pipeline == "download":
        run_download_pipeline()

    elif args.pipeline == "process":
        run_processing_pipeline()

    elif args.pipeline == "all":
        run_download_pipeline()
        run_processing_pipeline()


if __name__ == "__main__":
    main()