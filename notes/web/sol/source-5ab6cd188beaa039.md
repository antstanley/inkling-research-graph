---
type: document
title: "vLLM Observability"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/observability.md
description: Findings from the retrieved public document.
source_sha256: 791ce40eeae042fe854c1c72ec053d663d1bc34ea9ac4ac19d93635bb75a559c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo exposes vLLM engine metrics and its own runtime metrics through the same worker endpoint. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/observability.md)
- Each vLLM worker process writes metrics to separate files, and Dynamo aggregates them when Prometheus scrapes the metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/observability.md)
