---
type: document
title: "Embedding Cache"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/multimodal/embedding-cache.md
description: Findings from the retrieved public document.
source_sha256: 90457ffaf498c1475ae95aa0b141208a7c5da55d40773c651b87962724f7b83f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s CPU-side LRU cache stores vision encoder outputs so requests containing the same image can reuse its embedding. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/multimodal/embedding-cache.md)
- On a cache miss, the encode worker generates an embedding and sends it via NIXL to the prefill worker, which caches it. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/multimodal/embedding-cache.md)
