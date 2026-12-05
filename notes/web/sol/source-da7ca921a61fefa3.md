---
type: document
title: "Health Checks"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/health-checks.md
description: Findings from the retrieved public document.
source_sha256: 2aef17612743c6c14a62f864d84c74f745b923a8a31bca93e32bc7b644aec558
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo exposes per-component HTTP endpoints that Kubernetes and similar orchestrators can use for startup, liveness, and readiness probes. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/health-checks.md)
- Dynamo sends canary test requests to worker endpoints during idle periods and marks an endpoint unhealthy if the request times out. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/observability-local/health-checks.md)
