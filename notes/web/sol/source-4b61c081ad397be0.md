---
type: document
title: "Prometheus"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/observability.md
description: Findings from the retrieved public document.
source_sha256: 17a073763cbd6452a4d6b3f73974be0ee7ffae23f1ed9aa78f296deb9d3fc4ea
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo automatically exposes vLLM engine metrics alongside its own runtime metrics at a single worker endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/observability.md)
- Each worker process writes its metrics to separate files, and Dynamo aggregates them when Prometheus scrapes the metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/observability.md)
