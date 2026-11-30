---
type: document
title: "Prometheus"
resource: https://docs.nvidia.com/dynamo/v1.0.0/backends/tensor-rt-llm/prometheus-metrics.md
description: Findings from the retrieved public document.
source_sha256: c35c37c4e1cedfc4b667e228638dd4d3a46b197956e7d9e093096200c2c15199
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo automatically exposes TensorRT-LLM engine metrics alongside its own runtime metrics on the worker’s /metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/tensor-rt-llm/prometheus-metrics.md)
- Dynamo records KV cache transfer metrics in deployments with separate prefill and decode stages when a transfer occurs. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/tensor-rt-llm/prometheus-metrics.md)
