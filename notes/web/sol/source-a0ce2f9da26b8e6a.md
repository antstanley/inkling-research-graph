---
type: document
title: "Health Check Reference"
resource: https://docs.nvidia.com/dynamo/dev/reference/observability/health-checks.md
description: Findings from the retrieved public document.
source_sha256: 684480bb6bca5e94e5d36c5fa522017f52c475b0f0bc87c38b33112fb8dbba8a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo provides HTTP status endpoints for external monitoring and optional active health checks for idle worker endpoints. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/health-checks.md)
- Successful response chunks from normal traffic reset the worker health check idle timer even if delivery to the client fails. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/health-checks.md)

## Extracted text segment 2

- The source calls for separate checks for decoding generated media, downloading media from storage, and sending requests through the HTTP frontend. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/health-checks.md)
- The source recommends using engine logs and metrics to investigate a failed check before deciding whether to restart the worker. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/health-checks.md)
