---
type: document
title: "Observe a Local Deployment"
resource: https://docs.nvidia.com/dynamo/dev/cli/operations/observability.md
description: Findings from the retrieved public document.
source_sha256: 90471c3e3489137476d08d3836e704450360a277500e3f1e05f71cb24a3827d5
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Prometheus creates a labeled metric series after the first request that matches its labels. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/operations/observability.md)
- Dynamo’s local OpenTelemetry Collector routes traces to Tempo and logs to Loki. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/operations/observability.md)

## Extracted text segment 2

- The guide explains that OTLP and logging settings are process-local and need to be set for the frontend, router, and each worker before startup. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/operations/observability.md)
- The guide points to the Local Observability Stack Reference for service ports, configuration files, and optional profiles. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/operations/observability.md)
