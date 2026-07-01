from pathlib import Path
import base64
import requests


def baixar_pdf(url: str, caminho: Path):

    response = requests.get(
        url,
        headers={
            "User-Agent": "Mozilla/5.0"
        },
        timeout=(10, 180)
    )

    response.raise_for_status()

    try:
        pdf_bytes = base64.b64decode(response.text)
    except Exception:
        pdf_bytes = response.content

    caminho.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        caminho,
        "wb"
    ) as f:
        f.write(pdf_bytes)

    print(f"✔ {caminho}")