---
type: document
title: "Kimi-K2.6"
resource: https://docs.nvidia.com/dynamo/dev/recipes/kimi-k2-6.md
description: Findings from the retrieved public document.
source_sha256: 2e6a564a73db1dc502ee771a13ef15f5c562db829f89a6732eb174d05e4ae7f7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- All four Kimi-K2.6 deployment targets use aggregated vLLM with KV-aware routing, Eagle3 MLA speculative decoding, and LMCache CPU offload for the KV cache. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kimi-k2-6.md)
- The source reports benchmark results from replays of 15% trace subsets with four worker replicas per deployment. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kimi-k2-6.md)
