---
type: document
title: "Embedding Cache"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/multimodal/embedding-cache.md
description: Findings from the retrieved public document.
source_sha256: fc53dd7b4cdbf183c175ef2d0d37332c631976478409be86dbb9ef0806605aa3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo stores vision encoder outputs in a CPU-side LRU cache so requests containing the same image can reuse its embedding. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/multimodal/embedding-cache.md)
- When an embedding is missing from the cache, the encode worker generates it and sends it via NIXL to the prefill worker, which caches it. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/multimodal/embedding-cache.md)
