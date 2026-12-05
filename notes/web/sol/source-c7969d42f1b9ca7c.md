---
type: document
title: "KV Cache Offloading"
resource: https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm/kv-cache-offloading.md
description: Findings from the retrieved public document.
source_sha256: 696932d8f19ca4b3f740588f49c49dac12788f25bf8bc5aacbf2ca69f46a9776
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's vLLM offloading backends use CPU RAM and disk storage to extend effective KV cache capacity beyond GPU memory. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm/kv-cache-offloading.md)
- FlexKV lets nodes share cached key-value data and supports GPU, CPU, and SSD cache tiers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm/kv-cache-offloading.md)
