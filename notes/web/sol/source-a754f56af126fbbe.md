---
type: document
title: "Standalone KV Indexer"
resource: https://docs.nvidia.com/dynamo/v1.1.0/components/router/standalone-indexer.md
description: Findings from the retrieved public document.
source_sha256: 337d8dd01770d3f2867b0cadf1dafbd9bac63f0fc6e703b3f0a66d6bbd17e796
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The standalone KV indexer keeps a separate radix tree for each model and tenant pair, so overlap queries return scores only for that pair. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router/standalone-indexer.md)
- When a replica starts or restarts, it can recover its radix tree from a healthy peer before processing live worker events. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router/standalone-indexer.md)

## Extracted text segment 2

- The precomputed hash overlap endpoint expresses its scores as counts of matching tokens. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router/standalone-indexer.md)
- The standalone KV indexer detects missing event batches by tracking batch sequence numbers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router/standalone-indexer.md)
