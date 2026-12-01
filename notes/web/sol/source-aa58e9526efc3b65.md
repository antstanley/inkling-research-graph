---
type: document
title: "Metrics"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/observability-local/metrics.md
description: Findings from the retrieved public document.
source_sha256: 85fc7c8620f76d7e6dac6dea98046c6e3e29999a2766aa49497c969b4991ec8c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo serves its metrics as Prometheus Exposition Format text over HTTP at the /metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/observability-local/metrics.md)
- Dynamo tracks active frontend requests across three sequential pipeline stages: preprocessing, routing, and dispatch. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/observability-local/metrics.md)

## Extracted text segment 2

- Dynamo’s frontend populates model configuration metrics from backend worker registrations and labels each metric with the model name. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/observability-local/metrics.md)
- Dynamo’s router records the time spent in each phase of a routing decision as per-request histograms measured in milliseconds. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/observability-local/metrics.md)
