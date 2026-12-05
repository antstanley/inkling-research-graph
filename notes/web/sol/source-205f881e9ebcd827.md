---
type: document
title: "Embedding Cache"
resource: https://docs.nvidia.com/dynamo/v1.0.0/user-guides/multimodal/embedding-cache.md
description: Findings from the retrieved public document.
source_sha256: 36dcb1cb814561841c0852a6972acb0db0027a8606d1a5e05bbaa911a2f5952a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo stores vision encoder outputs in a CPU-side LRU cache and reuses them when the same image appears in later requests. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/multimodal/embedding-cache.md)
- On a cache miss, the encode worker generates the embedding and sends it via NIXL to the prefill worker, which caches it. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/multimodal/embedding-cache.md)
