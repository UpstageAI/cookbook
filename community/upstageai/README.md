# upstageai

An unofficial Python client for [Upstage AI](https://www.upstage.ai), providing a unified interface for Upstage APIs with synchronous and asynchronous support.

[GitHub](https://github.com/RektPunk/upstageai) · [PyPI](https://pypi.org/project/upstageai/)

## Overview

`upstageai` is a lightweight Python SDK designed to simplify interactions with Upstage AI APIs.

It provides a consistent interface for working with language models, embeddings, and document processing capabilities without having to manage individual HTTP requests.

## Key Features

- **Sync & Async:** Support for both synchronous and asynchronous API calls.
- **Responses API:** Generate responses with streaming support.
- **Embeddings:** Convert text into vector representations.
- **Document Classification:** Classify documents into predefined categories.
- **Information Extraction:** Extract structured information using custom schemas.
- **Document Parse:** Parse documents while preserving their structure and content.
- **File Search:** Upload documents, manage vector stores, and retrieve relevant information.

## Installation

Install the package using pip:

```bash
pip install upstageai
```

## Getting Started

Get an API key from the [Upstage Console](https://console.upstage.ai) and set it as an environment variable.

```bash
# macOS / Linux
export UPSTAGE_API_KEY="your-api-key"

# Windows PowerShell
$env:UPSTAGE_API_KEY = "your-api-key"
```

### Example: Generate a Response

```python
from upstageai import Upstage, ResponsesRequest

request = ResponsesRequest(input="What is Upstage Solar?")

with Upstage() as client:
    response = client.generate.create_response(request)
    print(response.output_text)
```

### Example: Generate Embeddings

```python
from upstageai import Upstage

with Upstage() as client:
    result = client.embed.embed(["hello", "world"])
    print(result.vectors)
```

## Examples by feature

The files in [`examples/`](examples/) are small, standalone scripts. They use the synchronous client and include comments that explain each step. Install the package and set `UPSTAGE_API_KEY` as shown above, then run a command below from the cookbook repository root.

| Example                                                        | What it demonstrates                                                                           | Run                                                              |
| -------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| [Responses API](examples/generate.py)                          | Stream Solar text as it arrives; the comments also show the non-streaming alternative.         | `python community/upstageai/examples/generate.py`                |
| [Embeddings](examples/embeddings.py)                           | Embed a batch of sentences and inspect vector sizes.                                           | `python community/upstageai/examples/embeddings.py`              |
| [Document Classification](examples/document_classification.py) | Classify the cookbook's sample invoice using labels and descriptions.                          | `python community/upstageai/examples/document_classification.py` |
| [Information Extraction](examples/information_extraction.py)   | Extract the sample invoice ID, date, and company with a JSON Schema.                           | `python community/upstageai/examples/information_extraction.py`  |
| [Document Parse](examples/document_parse.py)                   | Convert the cookbook's sample invoice layout and text to Markdown.                             | `python community/upstageai/examples/document_parse.py`          |
| [File Search](examples/file_search.py)                         | Index the cookbook's Document AI PDF, retrieve matching passages, and ask a grounded question. | `python community/upstageai/examples/file_search.py`             |

The document examples use files already included in the repository: `data/invoice.png` and `data/docai.pdf`. Each script locates the repository root from its own file path, so it works when launched from the repository root. The documents are sent to Upstage APIs when you run the examples.

## Documentation

For API references, and additional usage examples, visit the [upstageai GitHub repository](https://github.com/RektPunk/upstageai).

## Disclaimer

This is an unofficial, community-developed Python client and is not affiliated with or endorsed by Upstage AI. Usage is subject to the [Upstage AI Terms of Service](https://www.upstage.ai/terms-of-service).
