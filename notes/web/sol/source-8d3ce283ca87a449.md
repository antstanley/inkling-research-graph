---
type: document
title: "Global Router Configuration"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/global-router-configuration.md
description: Findings from the retrieved public document.
source_sha256: 4e5ab59894a5775f16b95cc18331c0f1705dab7e4018a085c3d84ebe988fa04c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s Global Router directs inference requests from the Frontend to private prefill or decode pools in a multi-pool deployment. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/global-router-configuration.md)
- The router selects a prefill pool using a two-dimensional grid keyed by input sequence length and the time-to-first-token target. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/global-router-configuration.md)

## Extracted text segment 2

- Decode routing selects a pool using the request's token-count bucket and ITL target. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/global-router-configuration.md)
- Aggregated routing uses TTFT and ITL targets by default and adds an input sequence length dimension when all three optional ISL settings are configured. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/global-router-configuration.md)
