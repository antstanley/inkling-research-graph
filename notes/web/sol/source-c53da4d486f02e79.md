---
type: document
title: "Known Issues and Mitigations"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/known-issues.md
description: Findings from the retrieved public document.
source_sha256: 71ad5431a70e0031c237abdb28e711a200b31b0fadd5c3dcc2c499c89bfcd5a3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In disaggregated TensorRT-LLM serving, an undersized token buffer can exhaust the KV cache under heavy load. Context transfers can then time out and leave workers deadlocked. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/known-issues.md)
- PyTorch can report an outdated NVIDIA driver when the container’s CUDA version requires a newer driver than the host provides. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/known-issues.md)
