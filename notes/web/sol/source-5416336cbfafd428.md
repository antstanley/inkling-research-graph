---
type: document
title: "Request Cancellation"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance/request-cancellation.md
description: Findings from the retrieved public document.
source_sha256: b8ad63e53e21a188901aa51daab1e7b3acb912552605418f2c7df6fd5e369fcf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo propagates request cancellation to downstream workers by automatically cancelling linked child contexts when their parent context is cancelled. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance/request-cancellation.md)
- Dynamo’s worker counter deduplicates cancellation signals so a request is counted once even when the worker detects both a control message and a socket closure. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance/request-cancellation.md)
