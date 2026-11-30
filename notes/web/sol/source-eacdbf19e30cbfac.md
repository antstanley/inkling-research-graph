---
type: document
title: "Dynamo Health Checks"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/observability-local/health-checks.md
description: Findings from the retrieved public document.
source_sha256: 040bf29e6ba3e3f04de86118f2c8757fc4cc04ed1a9af0c496768a0171fb43ad
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo exposes per-component HTTP endpoints that orchestrators such as Kubernetes can use for startup, liveness, and readiness probes. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/observability-local/health-checks.md)
- Dynamo's canary health checks send periodic test requests to idle worker endpoints and skip checks while normal traffic is active. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/observability-local/health-checks.md)
