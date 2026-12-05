---
type: document
title: "File search"
resource: https://aistudio.google.com/docs/file-search.md
description: Findings from the retrieved public document.
source_sha256: 6259d07354238fe6a660ea4f3c07c9b2fa32740cb2519faa631a92e678bfd81b
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Gemini File Search splits imported data into chunks and indexes them so it can retrieve information relevant to a prompt. [Primary source](https://aistudio.google.com/docs/file-search.md)
- Gemini uses information retrieved by File Search as context when generating an answer. [Primary source](https://aistudio.google.com/docs/file-search.md)

## Extracted text segment 2

- File Search converts queries into embeddings and uses similarity to retrieve relevant document chunks. [Primary source](https://aistudio.google.com/docs/file-search.md)
- The documentation states that the File API deletes raw uploads after 48 hours. [Primary source](https://aistudio.google.com/docs/file-search.md)

## Extracted text segment 3

- Custom file metadata stores key-value pairs that can narrow a File Search query to matching documents. [Primary source](https://aistudio.google.com/docs/file-search.md)
- File Search responses can cite the passages from uploaded documents that the model used to answer. [Primary source](https://aistudio.google.com/docs/file-search.md)

## Extracted text segment 4

- For paginated documents such as PDFs, File Search citations can identify the page where the cited information was found. [Primary source](https://aistudio.google.com/docs/file-search.md)
- When the model cites an image chunk, the API includes a media ID that stays stable across searches and can retrieve the same chunk. [Primary source](https://aistudio.google.com/docs/file-search.md)

## Extracted text segment 5

- Each file citation annotation in a File Search response carries the custom metadata for the cited document. [Primary source](https://aistudio.google.com/docs/file-search.md)
- Gemini 3 and Gemini 4 models can use File Search alongside custom functions in the same interaction. [Primary source](https://aistudio.google.com/docs/file-search.md)
