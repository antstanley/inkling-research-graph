---
type: document
title: "KV Cache Offloading"
resource: https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/kv-cache-offloading.md
description: Findings from the retrieved public document.
source_sha256: aa365422fc8e58e0581f406596fa5d17a801372fe3961b4996d6517f5f6d34f1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's vLLM offloading backends use CPU RAM and disk storage to extend effective KV cache capacity beyond GPU memory. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/kv-cache-offloading.md)
- FlexKV supports GPU, CPU, and SSD cache tiers and allows KV cache entries to be reused across nodes. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/kv-cache-offloading.md)
