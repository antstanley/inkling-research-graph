---
type: document
title: "TensorRT-LLM | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/overview
description: Findings from the retrieved public document.
source_sha256: 9bcb855cee6e99754fc8879596f2e47e7b80054ed7c1287c101ff4bb29a645d0
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo runs TensorRT-LLM engines in its distributed runtime and supports disaggregated serving and KV-aware routing. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/overview)
- The experimental sidecar runs the Dynamo worker separately from TensorRT-LLM and connects it to the engine through its native gRPC API. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/overview)
