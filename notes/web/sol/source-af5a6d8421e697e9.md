---
type: document
title: "Dynamo Health Checks"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/observability-local/health-checks.md
description: Findings from the retrieved public document.
source_sha256: 9b8e611052dda161e25e0e7559f31d6067ae4d353f19be50f3a194f97b3083cd
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo exposes per-component HTTP endpoints for startup, liveness, and readiness probes in orchestrators such as Kubernetes. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/observability-local/health-checks.md)
- Dynamo sends canary requests to idle worker endpoints and resets the canary timer when normal traffic resumes. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/observability-local/health-checks.md)
