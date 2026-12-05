---
type: document
title: "codecs — Codec registry and base classes — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/codecs.html
description: Findings from the retrieved public document.
source_sha256: e5681b2e6f24f920159db675480630318046c58d5cc1dd96571af011160a7349
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Python’s codec lookup checks the registry cache before consulting registered search functions. [Primary source](https://docs.python.org/3/library/codecs.html)
- The EncodedFile wrapper converts data between the caller’s encoding and the underlying file’s encoding. [Primary source](https://docs.python.org/3/library/codecs.html)

## Extracted text segment 2

- Python’s codec registry lets callers register custom error handlers by name and select them for encoding or decoding. [Primary source](https://docs.python.org/3/library/codecs.html)
- When the final flag is true, a Python incremental decoder must process all remaining input and flush its buffers. [Primary source](https://docs.python.org/3/library/codecs.html)

## Extracted text segment 3

- StreamRecoder converts stream data between encodings in both directions. [Primary source](https://docs.python.org/3/library/codecs.html)
- Python’s utf-8-sig decoder skips the UTF-8 signature when it appears at the start of the input. [Primary source](https://docs.python.org/3/library/codecs.html)

## Extracted text segment 4

- Python's codec infrastructure supports general data transformations as well as text encodings. [Primary source](https://docs.python.org/3/library/codecs.html)
- Python's utf_8_sig codec skips an optional UTF-8 byte order mark at the start of the input when decoding. [Primary source](https://docs.python.org/3/library/codecs.html)
