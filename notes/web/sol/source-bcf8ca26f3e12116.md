---
type: document
title: "Global Router Configuration"
resource: https://docs.nvidia.com/dynamo/dev/reference/components/global-router-configuration.md
description: Findings from the retrieved public document.
source_sha256: 4e5ab59894a5775f16b95cc18331c0f1705dab7e4018a085c3d84ebe988fa04c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s Global Router receives inference requests from the frontend and directs them to private prefill or decode pools. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/global-router-configuration.md)
- The prefill routing strategy selects a pool using a two-dimensional grid keyed by input sequence length and the target time to first token. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/global-router-configuration.md)

## Extracted text segment 2

- The decode routing strategy selects a pool using the request's context-length bucket and inter-token latency target. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/global-router-configuration.md)
- For requests carrying a priority from their agent context, the router checks rules in list order and uses the first matching rule's target pool in place of the grid result. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/global-router-configuration.md)
