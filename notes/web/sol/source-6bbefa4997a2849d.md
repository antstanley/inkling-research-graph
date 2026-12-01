---
type: document
title: "Known Issues and Mitigations"
resource: https://docs.nvidia.com/dynamo/v1.1.1/backends/tensor-rt-llm/known-issues-and-mitigations.md
description: Findings from the retrieved public document.
source_sha256: 75311db23879d94f359f26a0ea72790bcfd5fe9032ee29cb6f15ac0f2554e276
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The documentation reports that sustained heavy traffic can leave TensorRT-LLM workers unresponsive in disaggregated serving mode. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/tensor-rt-llm/known-issues-and-mitigations.md)
- The documentation attributes the deadlock to KV cache exhaustion under heavy load when the cache transceiver's token buffer limit is below the longest input sequence being processed. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/tensor-rt-llm/known-issues-and-mitigations.md)
