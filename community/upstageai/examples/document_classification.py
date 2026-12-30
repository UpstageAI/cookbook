"""Choose a document category with the Document Classification API."""

import sys
from pathlib import Path

from upstageai import Upstage

REPO_ROOT = Path(__file__).resolve().parents[3]
SAMPLE_DOCUMENT = REPO_ROOT / "data" / "invoice.png"


def main() -> None:
    # Print Unicode API responses correctly.
    sys.stdout.reconfigure(encoding="utf-8")

    # Resolve the bundled sample from this file so any working directory works.
    if not SAMPLE_DOCUMENT.is_file():
        raise FileNotFoundError(f"Sample document not found: {SAMPLE_DOCUMENT}")

    # Define the categories the API can choose from.
    labels = [
        ("invoice", "A bill requesting payment for goods or services."),
        ("receipt", "Proof that payment for goods or services was made."),
        ("purchase_order", "A buyer's request to purchase goods or services."),
    ]

    with Upstage() as client:
        result = client.classify.classify(SAMPLE_DOCUMENT, labels)

    # Print the category selected by the API.
    print(f"Category: {result.label}")


if __name__ == "__main__":
    main()
