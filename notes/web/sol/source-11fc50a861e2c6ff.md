---
type: document
title: "Standalone KV Indexer"
resource: https://docs.nvidia.com/dynamo/v1.0.2/components/router/standalone-indexer.md
description: Findings from the retrieved public document.
source_sha256: 9c5ab2b2ddb5249382935a6c7280d3fee8e9afc9014f45ae6d8915b214101b02
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The standalone KV indexer tracks cached blocks in a radix tree and provides HTTP endpoints for worker queries and management. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/standalone-indexer.md)
- On startup or after a crash, an indexer replica can restore its radix tree from a healthy peer before processing live events. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/standalone-indexer.md)

## Extracted text segment 2

- The hash-based overlap query reports scores as counts of matched tokens. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/standalone-indexer.md)
- The standalone KV indexer detects missing event batches by tracking batch sequence numbers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/standalone-indexer.md)
