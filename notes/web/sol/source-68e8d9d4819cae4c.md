---
type: document
title: "Reference Guide"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/reference-guide.md
description: Findings from the retrieved public document.
source_sha256: 14c15d971522c4498bb9a456bc7b342bb930568ce57a67c2e3eb8b272c24c1b2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In disaggregated serving, Dynamo’s TensorRT-LLM backend can transfer KV cache through NIXL with UCX, NIXL with Libfabric, or UCX directly. NIXL with UCX is the default. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/reference-guide.md)
- When a user cancels a request, Dynamo automatically cancels it across all workers and frees compute resources for other requests. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/reference-guide.md)
