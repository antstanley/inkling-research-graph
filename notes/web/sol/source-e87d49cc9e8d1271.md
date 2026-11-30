---
type: document
title: "Prometheus"
resource: https://docs.nvidia.com/dynamo/v1.0.2/backends/tensor-rt-llm/observability.md
description: Findings from the retrieved public document.
source_sha256: 05cfaf68b6bb1c400101eb8a99375ca8a7bfef7449ec9c62429ea659bc32a6b7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo exposes TensorRT-LLM engine metrics and its own runtime metrics through the same worker metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/tensor-rt-llm/observability.md)
- Dynamo records KV cache transfer metrics only when a transfer occurs in a deployment with separate prefill and decode stages. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/tensor-rt-llm/observability.md)
