---
type: document
title: "Router Design"
resource: https://docs.nvidia.com/dynamo/v1.0.1/design-docs/component-design/router-design.md
description: Findings from the retrieved public document.
source_sha256: 06df520d2fa055d06345cbd307a12c3b204964219b4db2a8bfbd55f67e692eec
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo KV Router scores each worker by adding its estimated decode load to a weighted estimate of how many blocks need fresh prefill computation. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/component-design/router-design.md)
- The KVIndexer keeps a shared prefix tree of cached blocks and stores worker IDs on its nodes to count cache matches for each worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/component-design/router-design.md)

## Extracted text segment 2

- The router detects gaps in each worker’s event sequence and retrieves missing events from that worker’s local indexer. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/component-design/router-design.md)
- Router replicas use NATS Core to synchronize locally predicted active-block counts used as load metrics. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/component-design/router-design.md)
