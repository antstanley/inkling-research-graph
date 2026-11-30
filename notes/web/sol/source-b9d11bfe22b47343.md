---
type: document
title: "Distributed Tracing with Tempo"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/observability-local/tracing.md
description: Findings from the retrieved public document.
source_sha256: 5b3ba3993d766ab904c4586bb092304f123687c157feb4cd38bf720c07b09029
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses OpenTelemetry to trace requests across its frontend and workers, exports the traces to Tempo over OTLP, and displays them in Grafana. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/observability-local/tracing.md)
- The single-GPU tracing demo runs prefill and decode on the same GPU, while the disaggregated setup runs them on separate GPUs. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/observability-local/tracing.md)
