---
type: document
title: "Router Design"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/router-design.md
description: Findings from the retrieved public document.
source_sha256: 32e36a067d59943806acc255badb0f28a7db8a749683881f268a114219090c79
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo KV Router scores workers using cache-adjusted prefill load, estimated decode blocks, and an optional cost for active requests. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/router-design.md)
- The KVIndexer tracks cached blocks across workers in a prefix tree and uses worker IDs stored at each node to count matches per worker. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/router-design.md)

## Extracted text segment 2

- Routers detect gaps in each worker’s KV cache event sequence and query that worker’s local indexer to recover missed events. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/router-design.md)
- With replica sync enabled, routers exchange request lifecycle predictions to improve their estimates of active load across replicas. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/router-design.md)
