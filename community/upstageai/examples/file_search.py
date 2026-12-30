"""Index one document, search it, and ask a question grounded in its text."""

import sys
import time
from pathlib import Path

from upstageai import ExpiresAfter, Upstage

REPO_ROOT = Path(__file__).resolve().parents[3]
SAMPLE_DOCUMENT = REPO_ROOT / "data" / "docai.pdf"
QUESTION = "What features does Upstage Document AI provide?"


def main() -> None:
    # Print Unicode API responses correctly.
    sys.stdout.reconfigure(encoding="utf-8")

    # Resolve the bundled sample from this file so any working directory works.
    if not SAMPLE_DOCUMENT.is_file():
        raise FileNotFoundError(f"Sample document not found: {SAMPLE_DOCUMENT}")

    with Upstage() as client:
        # Upload the sample and create a vector store to index its contents.
        uploaded_file = client.file_search.files.upload(SAMPLE_DOCUMENT)
        store = client.file_search.vector_stores.create(
            name=f"example-{SAMPLE_DOCUMENT.stem}",
            file_ids=[uploaded_file.id],
            # Remove the demo vector store automatically after one day.
            expires_after=ExpiresAfter(days=1),
        )

        # Wait for indexing to finish before searching the document.
        deadline = time.monotonic() + 300
        while time.monotonic() < deadline:
            indexed_file = client.file_search.vector_stores.files.retrieve(
                store.id,
                uploaded_file.id,
            )
            status = (indexed_file.status or "").lower()
            if status == "completed":
                break
            if status in {"failed", "cancelled", "canceled"}:
                raise RuntimeError(f"Document indexing failed: {status}")
            print(f"Waiting for indexing... ({status or 'in progress'})")
            time.sleep(2)
        else:
            raise TimeoutError("Document indexing did not finish within 5 minutes.")

        # Search the document and print the matching passages.
        matches = client.file_search.search(
            store.id,
            query=QUESTION,
            max_num_results=3,
        )
        print("Matching passages:")
        for match in matches.data:
            print(f"- {match.filename}: {match.text}\n")

        # Ask Solar to answer the question using the indexed document.
        answer = client.file_search.create_response(
            input=QUESTION,
            tools=[{"type": "file_search", "vector_store_ids": [store.id]}],
        )
        print("Answer:")
        print(answer.output_text)

        # Delete the vector store and uploaded file after the example finishes.
        client.file_search.vector_stores.delete(store.id)
        client.file_search.files.delete(uploaded_file.id)


if __name__ == "__main__":
    main()
