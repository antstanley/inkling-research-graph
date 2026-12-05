---
type: document
title: "Standalone KV Indexer"
resource: https://docs.nvidia.com/dynamo/v1.1.1/components/router/standalone-indexer.md
description: Findings from the retrieved public document.
source_sha256: 32bcbbdfc6dd155e4555d3731dce9e8248b2620d74889e387cc365e8a07187cf
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The standalone KV indexer ingests cache events directly from workers over ZMQ. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/router/standalone-indexer.md)
- The indexer isolates cache state by maintaining a separate radix tree for each model and tenant combination. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/router/standalone-indexer.md)

## Extracted text segment 2

- The indexer reports cumulative prefix matches across the device, host-pinned memory, and disk tiers for each instance. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/router/standalone-indexer.md)
- The indexer detects missing event batches by tracking batch sequence numbers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/router/standalone-indexer.md)
