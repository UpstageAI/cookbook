"""Convert a document into Markdown with the Document Parse API."""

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

    with Upstage() as client:
        # Request Markdown so headings and tables are easy to read.
        result = client.parse.parse(
            SAMPLE_DOCUMENT,
            {"output_formats": ["markdown"]},
        )

    # Print each Markdown element in document order.
    for element in result.elements:
        if element.content and element.content.markdown:
            print(element.content.markdown)
            print()


if __name__ == "__main__":
    main()
