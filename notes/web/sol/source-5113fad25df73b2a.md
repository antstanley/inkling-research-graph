---
type: document
title: "KV Cache Offloading"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/kv-cache-offloading.md
description: Findings from the retrieved public document.
source_sha256: 359ab29e7a91337ae474d6095ac3bbd687b7b817d2e1b47bc11efa6315f56e58
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo supports multiple vLLM backends that use CPU RAM and disk to extend KV cache capacity beyond GPU memory. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/kv-cache-offloading.md)
- FlexKV supports sharing cached KV data across nodes and provides cache tiers in GPU memory, CPU memory, and SSD storage. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/kv-cache-offloading.md)
