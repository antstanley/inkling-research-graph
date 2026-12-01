---
type: document
title: "Router Design"
resource: https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/router-design.md
description: Findings from the retrieved public document.
source_sha256: fb54697161f15b306a46a80fe1ea8d4ead8ff0e08501c194349bd9f2bd4bae2b
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's KV Router scores workers by adding their estimated decoding load to a weighted estimate of the blocks that still need prefill. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/router-design.md)
- The KVIndexer uses a prefix tree to track cached blocks across workers and stores worker IDs on each node to count matches per worker. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/router-design.md)

## Extracted text segment 2

- When the router detects a gap in a worker's event sequence, it queries that worker's local indexer to recover the missing events. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/router-design.md)
- Router replicas use NATS Core messaging to synchronize their local predictions of active blocks. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/router-design.md)
