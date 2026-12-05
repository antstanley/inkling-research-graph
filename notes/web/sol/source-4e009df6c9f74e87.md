---
type: document
title: "Request Rejection"
resource: https://docs.nvidia.com/dynamo/v1.0.0/user-guides/fault-tolerance/request-rejection.md
description: Findings from the retrieved public document.
source_sha256: 77e3c432dc6a27ad0b18c052601934036dcfd08f21a1a9a264fbf448065c4f5a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo returns HTTP 503 for new requests when all workers exceed their configured busy thresholds, signaling clients to retry later. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/fault-tolerance/request-rejection.md)
- Dynamo marks a worker with multiple data-parallel ranks as busy only when every rank is busy. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/fault-tolerance/request-rejection.md)
