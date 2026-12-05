---
type: document
title: "Metric Labels"
resource: https://docs.nvidia.com/dynamo/dev/reference/observability/metric-labels.md
description: Findings from the retrieved public document.
source_sha256: e8765ae796c6bef2bcb115b280eb7a15745ea854a52542a5a5415817c4646f9d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo automatically adds runtime labels to every metric registered through its namespace, component, and endpoint hierarchy. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metric-labels.md)
- Prometheus adds Kubernetes-specific labels when it scrapes Dynamo pods in a Kubernetes deployment. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metric-labels.md)

## Extracted text segment 2

- The Dynamo frontend metric tracks active requests across three sequential stages and counts each request in one stage at a time. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metric-labels.md)
- For streamed 2xx responses, the EPP measures time to first token from receipt of the request headers to the first non-empty response chunk. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metric-labels.md)
