---
type: document
title: "Request Migration | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/request-migration
description: Findings from the retrieved public document.
source_sha256: a1a779a08c03c9181784a7bd4bc0a1f3fa31efc13582b7847d8e407ccbb4aa25
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo can resume an in-progress generation on a healthy worker after a worker fails or its shutdown grace period expires. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/request-migration)
- Dynamo caches token state for each active request so a replacement worker can replay it during migration. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/request-migration)
