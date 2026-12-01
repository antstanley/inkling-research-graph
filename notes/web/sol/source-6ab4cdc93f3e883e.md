---
type: document
title: "Known Issues and Mitigations"
resource: https://docs.nvidia.com/dynamo/v1.1.0/backends/tensor-rt-llm/known-issues-and-mitigations.md
description: Findings from the retrieved public document.
source_sha256: 60d1cf023dddbe7651d1ab861e4d1746a887ea3af7587c3cbbc0e59f715c31bf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The documentation reports that under heavy load, KV cache exhaustion can cause context transfers to time out and deadlock TensorRT-LLM workers in disaggregated serving. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/tensor-rt-llm/known-issues-and-mitigations.md)
- The documented mitigation is to set the cache transceiver's max_tokens_in_buffer above the maximum expected input sequence length. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/tensor-rt-llm/known-issues-and-mitigations.md)
