---
type: document
title: "Prometheus"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/tensor-rt-llm/observability.md
description: Findings from the retrieved public document.
source_sha256: 8b3112c7564650e060bed0f8d9181ab06c436614300641f5ff0f3f81119457d2
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo exposes TensorRT-LLM engine metrics and its own runtime metrics through a single worker endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/tensor-rt-llm/observability.md)
- Dynamo records KV cache transfer metrics only when a transfer occurs in a deployment with separate prefill and decode workers. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/tensor-rt-llm/observability.md)

## Extracted text segment 2

- Dynamo runtime metrics use the dynamo_ prefix and share the /metrics endpoint with TensorRT-LLM metrics. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/tensor-rt-llm/observability.md)
- Dynamo implements runtime metrics in Rust and keeps the Prometheus metric name constants in a separate source file. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/tensor-rt-llm/observability.md)
