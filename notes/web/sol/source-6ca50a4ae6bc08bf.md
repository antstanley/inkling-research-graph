---
type: document
title: "LLM Deployment using vLLM"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/components/backends/v-llm.md
description: Findings from the retrieved public document.
source_sha256: 8afb646cc5f2957c5b8140bb43caa4844c631391e2588f73168d0c67254b73f1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo integrates with vLLM through native KV cache events, NIXL transfers, and metrics reporting to support cache-aware routing and separate prefill from decoding. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/backends/v-llm.md)
- Dynamo propagates request cancellation across all workers, freeing compute resources for other requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/backends/v-llm.md)
