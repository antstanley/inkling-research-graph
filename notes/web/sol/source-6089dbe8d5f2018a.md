---
type: document
title: "Router Guide"
resource: https://docs.nvidia.com/dynamo/v1.0.0/user-guides/kv-cache-aware-routing.md
description: Findings from the retrieved public document.
source_sha256: d0ba376a6a82cd03b3b91f7be9a3b932b59464478952b3363493aed07a0d4c58
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Dynamo KV Router scores workers by combining prefill cost, which depends on cached blocks, with decoding load. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/kv-cache-aware-routing.md)
- By default, the Dynamo KV Router uses events from workers to track when KV cache blocks are created or deleted. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/kv-cache-aware-routing.md)

## Extracted text segment 2

- Dynamo supports disaggregated serving by assigning prompt processing and token generation to separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/kv-cache-aware-routing.md)
- In approximate routing mode, the router estimates KV cache state from its own routing decisions and uses expiration and pruning to maintain those estimates. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/kv-cache-aware-routing.md)

## Extracted text segment 3

- With router replica synchronization enabled, replicas share active blocks through NATS Core and exchange routing decisions to keep load estimates consistent. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/kv-cache-aware-routing.md)
- The Dynamo documentation states that JetStream retains cached prefix blocks for one hour and that new router replicas restore prefix state at startup. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/kv-cache-aware-routing.md)
