---
type: document
title: "Router Guide"
resource: https://docs.nvidia.com/dynamo/v1.0.0/components/router/router-guide.md
description: Findings from the retrieved public document.
source_sha256: d0ba376a6a82cd03b3b91f7be9a3b932b59464478952b3363493aed07a0d4c58
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Dynamo’s KV Router weighs the estimated cost of uncached prefill blocks against each worker’s decode load when routing requests. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/router/router-guide.md)
- With KV event tracking enabled, the router tracks cache state from worker notifications when KV blocks are created or removed. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/router/router-guide.md)

## Extracted text segment 2

- In approximate routing mode, Dynamo estimates KV cache state from its own routing decisions and uses TTL-based expiration and pruning to remove stale entries. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/router/router-guide.md)
- Dynamo's disaggregated serving assigns prompt processing and token generation to separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/router/router-guide.md)

## Extracted text segment 3

- In JetStream mode, router replicas restore prefix cache state on startup using JetStream events and NATS object store snapshots. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/router/router-guide.md)
- With active block synchronization enabled, router replicas share active decoding block information over NATS Core. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/router/router-guide.md)
