---
type: document
title: "Health Checks"
resource: https://docs.nvidia.com/dynamo/v1.0.1/user-guides/observability-local/health-checks.md
description: Findings from the retrieved public document.
source_sha256: 0ea096e96b7da384206b17a5d0d901f3e60eb4090ef7e26ff604914990ada7f0
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo exposes per-component HTTP endpoints that orchestrators such as Kubernetes can use for startup, liveness, and readiness probes. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/observability-local/health-checks.md)
- Dynamo’s canary health checks send test requests to idle worker endpoints and mark them unhealthy if they fail to respond before the configured timeout. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/observability-local/health-checks.md)
