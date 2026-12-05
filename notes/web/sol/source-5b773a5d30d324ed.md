---
type: document
title: "Metrics"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/metrics.md
description: Findings from the retrieved public document.
source_sha256: e868df6268d3746e8f4a3033eb68f68ffc9a027c798bf75a40b02cf337d5df49
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Dynamo publishes metrics as Prometheus text through its /metrics HTTP endpoint and labels its own metrics with the source namespace, component, and endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/metrics.md)
- Dynamo registers labeled metrics as families. A time series for a specific label combination appears in /metrics after the first with_label_values call for that combination. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/metrics.md)

## Extracted text segment 2

- Dynamo’s frontend stage gauge tracks requests through three sequential stages: preprocessing, routing, and dispatch. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/metrics.md)
- Dynamo populates frontend model configuration metrics using data supplied when backend workers register. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/metrics.md)

## Extracted text segment 3

- Dynamo’s frontend records how long each phase of a routing decision takes in millisecond histograms when KV routing enables DRT discovery. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/metrics.md)
- Dynamo exposes a gauge for pending scheduler requests when a router queue threshold is configured. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/metrics.md)
