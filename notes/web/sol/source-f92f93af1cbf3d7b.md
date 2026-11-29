---
type: document
title: "Embedding a batch of contents"
resource: https://aistudio.google.com/api-reference/embeddings/batch-embed-contents.md
description: Findings from the retrieved public document.
source_sha256: 97a831f7b30524d547cfc2dbe27597156174b71eb936bae684a98430bce59ef0
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Gemini API batch embedding endpoint generates multiple vectors from a batch of text strings. [Primary source](https://aistudio.google.com/api-reference/embeddings/batch-embed-contents.md)
- Each embedding request in the batch must use the model selected for the whole batch. [Primary source](https://aistudio.google.com/api-reference/embeddings/batch-embed-contents.md)

## Extracted text segment 2

- The batch embedding response returns embeddings in the order of the corresponding requests. [Primary source](https://aistudio.google.com/api-reference/embeddings/batch-embed-contents.md)
- The API represents each content embedding as a list of floating-point numbers. [Primary source](https://aistudio.google.com/api-reference/embeddings/batch-embed-contents.md)

## Extracted text segment 3

- Setting the output dimensionality removes trailing values from the embedding to reach the requested size. [Primary source](https://aistudio.google.com/api-reference/embeddings/batch-embed-contents.md)
- Embedding usage metadata lists the modalities processed in the request input. [Primary source](https://aistudio.google.com/api-reference/embeddings/batch-embed-contents.md)
