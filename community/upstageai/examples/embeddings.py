"""Turn a few sentences into vectors with the Embeddings API."""

import sys

from upstageai import Upstage


def main() -> None:
    # Print Unicode API responses correctly.
    sys.stdout.reconfigure(encoding="utf-8")

    # Choose a few texts to turn into vectors.
    sentences = [
        "A cat is sleeping on the sofa.",
        "A kitten is taking a nap.",
        "The train arrived at the station.",
    ]

    with Upstage() as client:
        # Send all texts in one request and get one vector for each text.
        result = client.embed.embed(sentences)

    # Show each vector's size and a few example values.
    for sentence, vector in zip(sentences, result.vectors, strict=True):
        print(f"Sentence: {sentence}")
        print(f"Vector length: {len(vector)}")
        print(f"First 5 values: {vector[:5]}\n")


if __name__ == "__main__":
    main()
