---
type: document
title: "Metrics"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/metrics.md
description: Findings from the retrieved public document.
source_sha256: e0c331252c384787cd6a1a91db12ae115b421206291c435f21e4288b956242a4
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Dynamo exposes metrics as Prometheus text at the /metrics HTTP endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/metrics.md)
- Dynamo’s metrics API supports four scopes: the distributed runtime, namespace, component, and endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/metrics.md)

## Extracted text segment 2

- Dynamo’s frontend stage gauge increments when a request enters a pipeline stage and decrements when it leaves. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/metrics.md)
- Dynamo populates model configuration metrics from the first worker to register under a given model name. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/metrics.md)

## Extracted text segment 3

- Dynamo uses histograms to record how long each phase of a routing decision takes for each request. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/metrics.md)
- NIXL exposes Prometheus metrics for KV cache and embedding transfers on a separate port from Dynamo's metrics. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/observability-local/metrics.md)
