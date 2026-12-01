---
type: document
title: "vLLM"
resource: https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm.md
description: Findings from the retrieved public document.
source_sha256: fa1d863228db3f517df01d4f277c38b0b8c5e5dc44d116100bd6ca57b09ffe7d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo runs vLLM engines in its distributed runtime and preserves compatibility with vLLM’s native engine arguments. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm.md)
- Dynamo’s vLLM backend can run prefill and decode separately and transfer KV cache data between them using NIXL. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm.md)
