"""Extract invoice details from the cookbook sample using a JSON Schema."""

import json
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

    # Describe the fields to extract and their expected types.
    invoice_schema = {
        "type": "object",
        "properties": {
            "invoice_id": {
                "type": "string",
                "description": "Value next to Invoice ID",
            },
            "invoice_date": {
                "type": "string",
                "description": "Date next to Invoice Date",
            },
            "company": {
                "type": "string",
                "description": "Value next to Company",
            },
        },
        "required": ["invoice_id", "invoice_date", "company"],
        "additionalProperties": False,
    }

    with Upstage() as client:
        result = client.extract.extract(SAMPLE_DOCUMENT, invoice_schema)

    # Parse the JSON response and print it in a readable format.
    extracted_fields = json.loads(result.content or "{}")
    print(json.dumps(extracted_fields, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
