---
type: document
title: "Request Rejection"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/fault-tolerance/request-rejection.md
description: Findings from the retrieved public document.
source_sha256: 3dcbd1a29088bc5e3b2101c5931f868a2abba8e7c92604a81879e90644beab11
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo returns HTTP 503 for new requests when every worker exceeds its configured busy thresholds. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/fault-tolerance/request-rejection.md)
- Dynamo's background worker monitor updates the router's busy list when worker metrics change. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/fault-tolerance/request-rejection.md)
