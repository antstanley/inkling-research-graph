---
type: document
title: "Request Migration"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/request-migration.md
description: Findings from the retrieved public document.
source_sha256: 6737bbdd9f6eb0a4a3bf727034b1a4f03f14980ab8bcc6ef5d857ec13d4a3788
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo can resume an in-progress generation on a healthy worker after the original worker fails or its shutdown grace period expires. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/request-migration.md)
- Dynamo caches token state for each in-flight request so a replacement worker can replay it. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/request-migration.md)
