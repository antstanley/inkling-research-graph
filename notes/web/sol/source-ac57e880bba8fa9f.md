---
type: document
title: "Request Rejection"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance/request-rejection.md
description: Findings from the retrieved public document.
source_sha256: be03adfd07e4427623efb30cafb6c351c8645837dee9e3bf397529048ea0a5f8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo returns HTTP 503 for new requests when all workers exceed their configured busy thresholds. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance/request-rejection.md)
- Dynamo's background worker monitor recalculates which instances are busy when metrics change and updates the router's busy list. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance/request-rejection.md)
