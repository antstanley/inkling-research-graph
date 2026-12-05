---
type: document
title: "Request Rejection Architecture"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/fault-tolerance/request-rejection-architecture.md
description: Findings from the retrieved public document.
source_sha256: 173bb59f7ace1113067bb8b1087fc4517e91aa0141805125b7d0636c41d934db
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s Frontend avoids routing requests to busy workers and rejects a request when every eligible worker is busy. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/fault-tolerance/request-rejection-architecture.md)
- Frontend discovery admits the first checksum cohort it observes for each model and target group, so separate Frontends can select different cohorts. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/fault-tolerance/request-rejection-architecture.md)
