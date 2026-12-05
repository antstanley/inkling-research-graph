---
type: document
title: "A.X-K2"
resource: https://docs.nvidia.com/dynamo/dev/recipes/ax-k2.md
description: Findings from the retrieved public document.
source_sha256: 44c99eed3f7aca528fd68e8e4a16db7b40d4b87488491cd36a8c01a08cfee2c9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- All documented A.X-K2 deployment profiles use EAGLE3 with three speculative tokens. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/ax-k2.md)
- The source reports that at concurrency 64, disaggregated H200 serving delivered 66.92 output tokens per second per GPU versus 60.67 for aggregated serving. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/ax-k2.md)

## Extracted text segment 2

- The configuration table lists 32 H200 GPUs for each deployment and splits the disaggregated workers into two prefill and two decode workers. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/ax-k2.md)
- The disaggregated configuration uses NIXL/UCX over RDMA to transfer the KV cache. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/ax-k2.md)
