---
type: document
title: "TensorRT-LLM Observability"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/observability.md
description: Findings from the retrieved public document.
source_sha256: ed2e4130611bf8b1d3a4eb73bd42f66ff0534166f3ee7c4f89dfdfbb939b4cc4
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo exposes TensorRT-LLM engine metrics and its own runtime metrics through the same worker backend endpoint. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/observability.md)
- KV cache transfer metrics are recorded in disaggregated prefill and decode deployments only when a transfer occurs. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/observability.md)

## Extracted text segment 2

- TensorRT-LLM timestamps requests during C++ request construction when engine-level metrics are off, so end-to-end latency, time to first token, and queue time exclude some submission and IPC time. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/observability.md)
- Dynamo runtime metrics and TensorRT-LLM metrics are exposed through the same metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/observability.md)
