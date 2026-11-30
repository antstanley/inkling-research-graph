---
type: document
title: "Known Issues and Mitigations"
resource: https://docs.nvidia.com/dynamo/v1.0.0/backends/tensor-rt-llm/known-issues-and-mitigations.md
description: Findings from the retrieved public document.
source_sha256: 17ec1b45dde0d4f302800a30f9ff7ca97c3d98b219461a0669f9528782d27579
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The documentation reports that sustained heavy traffic can hang TensorRT-LLM workers in disaggregated serving, requiring a pod or process restart. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/tensor-rt-llm/known-issues-and-mitigations.md)
- The documentation recommends setting the cache transceiver's token buffer limit above the longest expected input sequence to prevent KV cache exhaustion. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/tensor-rt-llm/known-issues-and-mitigations.md)
