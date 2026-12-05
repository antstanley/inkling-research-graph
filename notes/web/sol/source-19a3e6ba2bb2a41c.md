---
type: document
title: "Configuration and Tuning"
resource: https://docs.nvidia.com/dynamo/v1.2.0/components/router/configuration-and-tuning.md
description: Findings from the retrieved public document.
source_sha256: dad6574cda6802fb6c7e83e078c76c023e607c61f44e0fc42fcbe1083bad3e8d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When every worker exceeds the configured prefill load threshold, the Dynamo router holds incoming requests in a priority queue until capacity becomes available. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/router/configuration-and-tuning.md)
- Dynamo can record routing decisions in a short-lived secondary index and use the larger cache overlap reported by either index for each worker. This lets requests with a shared prefix reuse the same worker before a KV event arrives. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/router/configuration-and-tuning.md)

## Extracted text segment 2

- With KV events disabled, the router estimates cache state from its own routing decisions and expires those estimates after a configured time. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/router/configuration-and-tuning.md)
- The router holds incoming requests in a priority queue while every worker exceeds the configured fraction of its token capacity, then dispatches requests as capacity becomes available. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/router/configuration-and-tuning.md)
