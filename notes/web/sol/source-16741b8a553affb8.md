---
type: document
title: "Embedding Cache"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/multimodal/embedding-cache.md
description: Findings from the retrieved public document.
source_sha256: 800649bcb7ef84e1ef12362995d78519076b601f47c4728f015335db1cdb655e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses a CPU-side least recently used cache to store vision encoder outputs and reuse them when the same image appears in later requests. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/multimodal/embedding-cache.md)
- The prefill worker owns the cache. On a cache miss, the encode worker sends the new embedding over NIXL, and the prefill worker caches it. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/multimodal/embedding-cache.md)
