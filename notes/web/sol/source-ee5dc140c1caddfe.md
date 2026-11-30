---
type: document
title: "Global Planner Deployment Guide"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/global-planner-guide.md
description: Findings from the retrieved public document.
source_sha256: a395e7a4dd1f52135e029fd55d65dcd45ea0075d617ed6b3edca5b5f92bd31d8
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- GlobalPlanner centralizes scaling for multiple DGDs, whether they expose separate endpoints or share one. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/global-planner-guide.md)
- In a shared-endpoint deployment, GlobalRouter selects a private pool and the pool's LocalRouter forwards the request to its workers. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/global-planner-guide.md)

## Extracted text segment 2

- GlobalRouter reads a JSON configuration that specifies pool namespaces and a routing grid for each request type. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/global-planner-guide.md)
- In a GlobalPlanner deployment, each pool’s planner forecasts demand using Prometheus metrics from its own LocalRouter. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/global-planner-guide.md)
