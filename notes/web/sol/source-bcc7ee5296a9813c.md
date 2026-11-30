---
type: document
title: "Observability"
resource: https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang/observability.md
description: Findings from the retrieved public document.
source_sha256: 60b938e415089b11d22bce007453e454ff57b7fe69a998311c5b04a4fcc48f91
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo exposes SGLang engine metrics and its own runtime metrics through the same worker endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang/observability.md)
- Dynamo propagates W3C Trace Context through SGLang requests so spans from the frontend, router, and workers can be correlated in a disaggregated deployment. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang/observability.md)

## Extracted text segment 2

- The guide describes using the Grafana and Prometheus APIs to collect observability metrics in workflows that run without a browser. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang/observability.md)
- Dynamo runtime metrics and SGLang metrics are exposed through the same metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang/observability.md)
