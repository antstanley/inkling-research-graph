---
type: document
title: "Observability"
resource: https://docs.nvidia.com/dynamo/v1.0.0/backends/sg-lang/observability.md
description: Findings from the retrieved public document.
source_sha256: a509a061be54134fcaf14b4568fe56ed99eb8e689f74525cd91a470e7a552b62
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo automatically exposes SGLang engine metrics alongside its own runtime metrics on a single worker endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/sg-lang/observability.md)
- With tracing enabled, the guide says each inference request produces one trace linking the frontend, KV router, worker handler, and SGLang engine. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/sg-lang/observability.md)

## Extracted text segment 2

- Grafana and Prometheus provide APIs for collecting observability metrics in workflows that run without a browser. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/sg-lang/observability.md)
- Dynamo runtime metrics and SGLang metrics are exposed through the same metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/sg-lang/observability.md)
