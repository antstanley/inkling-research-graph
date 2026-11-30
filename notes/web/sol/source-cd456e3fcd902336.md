---
type: document
title: "Logging"
resource: https://docs.nvidia.com/dynamo/v1.0.0/user-guides/observability-local/logging.md
description: Findings from the retrieved public document.
source_sha256: bea464280c41670ee013bd78dab7781f5c94888021aad03e44119c538ccb29cd
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When Dynamo uses JSONL logging, log entries include trace and span IDs that let operators correlate log messages with distributed traces. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/observability-local/logging.md)
- In Dynamo’s local observability stack, the OpenTelemetry Collector routes traces to Tempo and logs to Loki. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/observability-local/logging.md)

## Extracted text segment 2

- Dynamo attaches the custom request ID to every span and log entry for that request, linking distributed traces to application-level request tracking. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/observability-local/logging.md)
- vLLM and TensorRT-LLM each default to INFO and use their own environment variables to set log levels independently of Dynamo. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/observability-local/logging.md)
