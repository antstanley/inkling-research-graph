---
type: document
title: "Router Guide"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/kv-cache-aware-routing.md
description: Findings from the retrieved public document.
source_sha256: 44f77988f56cb853a5f622ff9596b23419d3c30d47a40379b2d2523e2cf75f3b
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo KV Router estimates per-worker prefill and decoding costs and uses KV cache overlap to reduce redundant computation. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/kv-cache-aware-routing.md)
- Device-aware weighted routing selects the CPU or non-CPU group with the lower capacity-normalized load, then sends the request to that group's least-loaded worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/kv-cache-aware-routing.md)

## Extracted text segment 2

- The KV router can run as a standalone service and direct requests to prefill workers in disaggregated serving setups. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/kv-cache-aware-routing.md)
- The router operations documentation covers replicas, remote indexers, persistence, and recovery. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/kv-cache-aware-routing.md)
