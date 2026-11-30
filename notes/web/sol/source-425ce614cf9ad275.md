---
type: document
title: "Distributed Tracing with Tempo"
resource: https://docs.nvidia.com/dynamo/v-0-7-0/user-guides/observability-local/tracing.md
description: Findings from the retrieved public document.
source_sha256: 8c816f1d5d5efb9b275ce0b41aee350d16ece72d9cafb53f15a132937077b02a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses OpenTelemetry to trace requests across frontend and worker components. It exports traces to Tempo over OTLP for visualization in Grafana. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/user-guides/observability-local/tracing.md)
- In the disaggregated deployment, separate GPUs handle prefill and decode. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/user-guides/observability-local/tracing.md)
