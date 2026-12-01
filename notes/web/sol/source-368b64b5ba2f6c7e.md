---
type: document
title: "Logging"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/logging.md
description: Findings from the retrieved public document.
source_sha256: db09d68cc256ebac275376eca0a5f7c53120aecb26df65457ac2a18ddc555f91
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo automatically creates spans for requests when JSONL logging is enabled and includes trace and span IDs for correlating logs with traces. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/logging.md)
- The local observability stack uses an OpenTelemetry Collector to route traces to Tempo and logs to Loki. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/logging.md)

## Extracted text segment 2

- Dynamo attaches the custom ID supplied in the x-request-id header to every span and log for that request as x_request_id, allowing applications to correlate their request records with traces. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/logging.md)
- vLLM uses VLLM_LOGGING_LEVEL to control its logging independently of Dynamo's DYN_LOG setting and defaults to INFO. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/logging.md)
