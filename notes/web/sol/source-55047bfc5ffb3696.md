---
type: document
title: "Flash Indexer: A Story of Inter-Galactic KV Routing"
resource: https://docs.nvidia.com/dynamo/v1.0.1/blog/flash-indexer.md
description: Findings from the retrieved public document.
source_sha256: 1608c9387aeedc92f6309605770b9738996837a547cd42c22047b4e85dc8b281
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo reports that its Flash Indexer tracks cached key-value blocks across all inference workers at 170 million operations per second. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/blog/flash-indexer.md)
- The Flash Indexer scores workers by how much of a request's prefix they have cached, allowing the router to select the worker with the longest match. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/blog/flash-indexer.md)

## Extracted text segment 2

- The positional indexer uses fixed-stride checkpoints and scans the skipped interval when workers stop matching to locate where each match ended. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/blog/flash-indexer.md)
- The source reports that the Flash Indexer sustained 170 million operations per second on Mooncake trace data, counting KV events and match requests together. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/blog/flash-indexer.md)
