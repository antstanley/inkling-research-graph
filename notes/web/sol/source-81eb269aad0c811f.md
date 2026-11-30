---
type: document
title: "Embedding Cache"
resource: https://docs.nvidia.com/dynamo/v1.0.1/user-guides/multimodal/embedding-cache.md
description: Findings from the retrieved public document.
source_sha256: 648b991ece420b62d093a79eec753349e9427dd5fdc5c497997271f2934958e0
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo stores vision encoder outputs in a CPU-side least recently used cache and reuses them when the same image appears in later requests. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/multimodal/embedding-cache.md)
- On a cache miss, the encode worker computes the embedding and sends it via NIXL to the prefill worker, which caches it. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/multimodal/embedding-cache.md)
