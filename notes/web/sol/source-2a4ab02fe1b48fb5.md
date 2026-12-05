---
type: document
title: "Request Cancellation"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/fault-tolerance/request-cancellation.md
description: Findings from the retrieved public document.
source_sha256: a253a8864c8e07548d856c1f04bf4477b2525e8ea0233fd6bc2e466eee093e58
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo automatically cancels linked child request contexts across downstream workers when a parent context is cancelled. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/fault-tolerance/request-cancellation.md)
- Dynamo's runtime counter records each cancelled request once, even when the worker detects both a control message and a socket closure. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/fault-tolerance/request-cancellation.md)
