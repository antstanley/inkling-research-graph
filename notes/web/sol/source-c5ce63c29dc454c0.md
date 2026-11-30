---
type: document
title: "Router Design"
resource: https://docs.nvidia.com/dynamo/v1.0.2/design-docs/component-design/router-design.md
description: Findings from the retrieved public document.
source_sha256: 106c36889b663c2cf2c26f0543853b9c536f2106faf49b0b075bd4aec1e3d38d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo scores each worker by adding a weighted estimate of the prefill blocks it must compute to its estimated decode load. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/component-design/router-design.md)
- The KVIndexer maintains a global prefix tree of cached blocks and stores worker IDs on its nodes to count cache matches per worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/component-design/router-design.md)

## Extracted text segment 2

- The router detects gaps in each worker's event sequence and retrieves missing events from that worker's local indexer. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/component-design/router-design.md)
- Each router replica uses a local slot manager to predict active block usage and shares those predictions with other replicas over NATS Core. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/component-design/router-design.md)
