---
type: document
title: "Logging"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/logging.md
description: Findings from the retrieved public document.
source_sha256: d87de60a0ec49d217dfd8433f099110cd9007577018545875be76f5f56d05e0f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When Dynamo uses JSONL logging, its log records include trace and span IDs for correlation with distributed traces. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/logging.md)
- In Dynamo's local observability stack, the OpenTelemetry Collector sends traces to Tempo and logs to Loki. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/logging.md)

## Extracted text segment 2

- Dynamo attaches a custom ID supplied in the x-request-id header to every span and log entry for that request, so operators can match them to application-level request records. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/logging.md)
- TensorRT-LLM reads TLLM_LOG_LEVEL once at import, so the variable must be set before the process starts. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/logging.md)
