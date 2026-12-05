---
type: document
title: "Known Issues and Mitigations"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/tensor-rt-llm/known-issues-and-mitigations.md
description: Findings from the retrieved public document.
source_sha256: 1054972775f9fae79e2d506981fa89d00c6add743151dd32d0b41b56d62dfca1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The documentation attributes TensorRT-LLM worker deadlocks under sustained load to KV cache exhaustion when the cache transfer buffer is smaller than the input sequence being processed. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/tensor-rt-llm/known-issues-and-mitigations.md)
- PyTorch can report a runtime error when the host NVIDIA driver is older than the version required by the container's CUDA runtime. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/tensor-rt-llm/known-issues-and-mitigations.md)
