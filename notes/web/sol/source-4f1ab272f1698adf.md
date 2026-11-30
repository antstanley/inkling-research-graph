---
type: document
title: "Distributed Tracing with Tempo"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/observability-local/tracing.md
description: Findings from the retrieved public document.
source_sha256: 9b83e113004d7b22f56a675dab1ccefb1b687996e38d8c91ef82dbfd53d40930
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses OpenTelemetry to trace requests across frontend and worker components, sends traces to Tempo over OTLP, and displays them in Grafana. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/observability-local/tracing.md)
- The single-GPU tracing demo runs both prefill and decode on one GPU. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/observability-local/tracing.md)
