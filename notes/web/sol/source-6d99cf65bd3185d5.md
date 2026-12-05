---
type: document
title: "Router Guide"
resource: https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-aware-routing.md
description: Findings from the retrieved public document.
source_sha256: a649ad58dd06b1c9c94add8ee3f50b8a765fd8dec8acf6c538881e2182643b8a
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Dynamo KV Router scores workers using the weighted cost of uncached prefill work plus the estimated decode load. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-aware-routing.md)
- In disaggregated serving, the frontend sends each request to a prefill worker before routing it to a decode worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-aware-routing.md)

## Extracted text segment 2

- KV cache routing selects a worker algorithmically and sends the request directly to that worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-aware-routing.md)
- By default, the router uses KV events from workers to track cache block creation and deletion. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-aware-routing.md)

## Extracted text segment 3

- Dynamo supports disaggregated serving by assigning prompt processing and token generation to separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-aware-routing.md)
- By default, Dynamo’s KV router rebuilds its cache index at startup by querying each worker’s local indexer. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-aware-routing.md)
