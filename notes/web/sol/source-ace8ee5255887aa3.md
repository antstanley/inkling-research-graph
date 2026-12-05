---
type: document
title: "Logging"
resource: https://docs.nvidia.com/dynamo/v1.0.1/user-guides/observability-local/logging.md
description: Findings from the retrieved public document.
source_sha256: 0e317d2f3d0f1b524eed6b53b7e1ec38efea17de9392757f5cc3f6bd652f2377
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When JSONL logging is enabled, Dynamo includes trace and span IDs in each log entry so operators can correlate logs with distributed traces. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/observability-local/logging.md)
- In Dynamo's local observability stack, the OpenTelemetry Collector sends traces to Tempo and logs to Loki. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/observability-local/logging.md)

## Extracted text segment 2

- Dynamo attaches a custom request ID to the request's spans and logs so teams can match traces to application-level request records. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/observability-local/logging.md)
- vLLM and TensorRT-LLM each default to INFO and have separate log-level settings from Dynamo. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/observability-local/logging.md)
