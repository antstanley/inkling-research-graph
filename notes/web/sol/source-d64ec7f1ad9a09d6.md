---
type: document
title: "Health Checks"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/observability-local/health-checks.md
description: Findings from the retrieved public document.
source_sha256: 1f0eacbd946776526b34336ec428a557815e9f3837fc8b54f84c987bd33a4378
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo provides per-component HTTP endpoints that Kubernetes can use for startup, liveness, and readiness probes. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/observability-local/health-checks.md)
- Dynamo sends lightweight canary requests to idle worker endpoints and marks an endpoint unhealthy if its canary request times out. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/observability-local/health-checks.md)
