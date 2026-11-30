---
type: document
title: "Request Cancellation"
resource: https://docs.nvidia.com/dynamo/v1.0.1/user-guides/fault-tolerance/request-cancellation.md
description: Findings from the retrieved public document.
source_sha256: 5bf521b78547b78f165e84fb6918ecd58a4b6039c99b1ea1587bd555dc912ae6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo cancels in-flight requests between workers so they can stop computing responses that are no longer needed. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/fault-tolerance/request-cancellation.md)
- Dynamo propagates a parent request's cancellation to every linked child context in the order the contexts were linked. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/fault-tolerance/request-cancellation.md)
