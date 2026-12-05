---
type: document
title: "Observability"
resource: https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/observability.md
description: Findings from the retrieved public document.
source_sha256: 71e47c47df25b3fbab87b933e8dc621337521da50c24705f8217bb494d463300
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo exposes SGLang engine metrics and its own runtime metrics through a single worker endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/observability.md)
- Dynamo propagates W3C Trace Context through SGLang requests so spans from the frontend, router, and workers can be correlated in a disaggregated deployment. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/observability.md)

## Extracted text segment 2

- Dynamo runtime metrics and SGLang metrics are exposed through a shared metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/observability.md)
- Headless benchmarking workflows can use the Grafana and Prometheus APIs to collect observability metrics alongside performance results. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/observability.md)
