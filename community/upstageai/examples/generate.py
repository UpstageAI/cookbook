"""Stream a Solar response and print each text part as it arrives."""

import sys

from upstageai import ResponsesRequest, Upstage


def main() -> None:
    # Print Unicode API responses correctly.
    sys.stdout.reconfigure(encoding="utf-8")

    with Upstage() as client:
        # Ask Solar for a short explanation.
        request = ResponsesRequest(
            instructions="Explain technical ideas in plain language.",
            input="What is a vector embedding? Give one short example.",
            max_output_tokens=300,
        )

        # Print each text part as soon as it arrives.
        print("Solar response:")
        for event in client.generate.stream_response(request):
            if event.type == "response.output_text.delta":
                print(event.delta or "", end="", flush=True)
        print()


if __name__ == "__main__":
    main()
