---
type: document
title: "vLLM"
resource: https://docs.nvidia.com/dynamo/v1.1.0/backends/v-llm.md
description: Findings from the retrieved public document.
source_sha256: 978c96d8275cea31c1302e9a1473bc65910730d794f48a0cb9f8a5f936cb63df
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo runs vLLM engines in its distributed runtime while preserving compatibility with vLLM’s native engine arguments. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/v-llm.md)
- Dynamo’s vLLM backend can separate prefill from decoding and use NIXL to transfer the KV cache between them. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/v-llm.md)
