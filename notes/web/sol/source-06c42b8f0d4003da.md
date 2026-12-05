---
type: document
title: "Request Rejection"
resource: https://docs.nvidia.com/dynamo/v1.0.1/user-guides/fault-tolerance/request-rejection.md
description: Findings from the retrieved public document.
source_sha256: 84e9a7d25331cb15f112fbd62e32efac4ac4e5f9ceccaade13b87597d5e99aae
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo returns HTTP 503 for new requests when all workers exceed their configured busy thresholds. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/fault-tolerance/request-rejection.md)
- Dynamo recalculates which worker instances are busy when their load metrics change. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/fault-tolerance/request-rejection.md)
