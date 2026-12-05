---
type: document
title: "Distributed Tracing with Tempo"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/observability-local/tracing.md
description: Findings from the retrieved public document.
source_sha256: 2fe7e3214803a81d8d4dcf477a5ee621ee377f501a3050c2b1cedb8ca35a2957
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses OpenTelemetry to trace requests across Frontend and Worker components, exports traces to Tempo via OTLP, and displays them in Grafana. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/observability-local/tracing.md)
- The guide covers a single-GPU tracing demo using Docker Compose. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/observability-local/tracing.md)
