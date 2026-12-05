---
type: document
title: "Dynamo Day 0 support for TokenSpeed"
resource: https://docs.nvidia.com/dynamo/dev/digest/tokenspeed-day-0.md
description: Findings from the retrieved public document.
source_sha256: 6a5d0a801eb1bfea1662a3a9fd7e5fe5c82619c555a2aa649e6c5054f2780425
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- TokenSpeed’s native C++ scheduler uses explicit state machines to represent request flow and cache operations. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/tokenspeed-day-0.md)
- Dynamo’s OpenAI-compatible frontend routes requests, streams responses, and handles cancellation when TokenSpeed runs as its backend. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/tokenspeed-day-0.md)
