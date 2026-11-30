---
type: document
title: "Request Rejection (Load Shedding)"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/fault-tolerance/request-rejection.md
description: Findings from the retrieved public document.
source_sha256: 22bc125dc39749a09a8e0b911369a61670beaeb731bacfc8882c7733a50f36e7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo returns HTTP 503 for new requests when all workers exceed their configured busy thresholds, signaling clients to retry later. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/fault-tolerance/request-rejection.md)
- Dynamo marks a worker with multiple data-parallel ranks as busy only when every rank is busy. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/fault-tolerance/request-rejection.md)
