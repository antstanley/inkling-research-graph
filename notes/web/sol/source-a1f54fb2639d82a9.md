---
type: document
title: "Observability"
resource: https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/observability.md
description: Findings from the retrieved public document.
source_sha256: 3bb8f856f4d7243fb2db272233ff8a557e0651d8a732d806dee2a433353c9f4e
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo automatically exposes SGLang engine metrics alongside its own runtime metrics on the same worker endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/observability.md)
- Dynamo passes W3C Trace Context headers through the SGLang request pipeline so operators can correlate traces across the frontend, router, and workers in a disaggregated deployment. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/observability.md)

## Extracted text segment 2

- Headless workflows can query Grafana and Prometheus through their APIs to collect observability data without a browser. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/observability.md)
- Dynamo runtime metrics and SGLang metrics are exposed through the same metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/observability.md)
