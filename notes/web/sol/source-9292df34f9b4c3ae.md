---
type: document
title: "Request Rejection"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/request-rejection.md
description: Findings from the retrieved public document.
source_sha256: 9328fd175a4c26983eac6d500857e3d4641d545f2f14023e98ae82e706c0b6c3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo sheds new requests when all eligible workers are overloaded to protect GPU memory and limit latency for requests already in flight. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/request-rejection.md)
- Exceeding any enabled threshold marks a data-parallel rank as busy. Dynamo treats a worker as busy once all its ranks are busy. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/request-rejection.md)
