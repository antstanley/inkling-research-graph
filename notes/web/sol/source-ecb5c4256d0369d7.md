---
type: document
title: "Reference Guide"
resource: https://docs.nvidia.com/dynamo/v1.0.2/backends/tensor-rt-llm/reference-guide.md
description: Findings from the retrieved public document.
source_sha256: a07e8e9ed6016b86774da0afc318c6ebc45cf3be1a9073bf2e1989208a6ebac8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- For disaggregated serving, Dynamo with TensorRT-LLM transfers KV cache through UCX by default and also supports experimental NIXL transfers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/tensor-rt-llm/reference-guide.md)
- When request migration is enabled, Dynamo can automatically move an in-progress request to a healthy worker if its current worker fails during generation. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/tensor-rt-llm/reference-guide.md)
