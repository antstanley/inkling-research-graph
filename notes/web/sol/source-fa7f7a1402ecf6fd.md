---
type: document
title: "Dynamo Day 0 support for TokenSpeed"
resource: https://docs.nvidia.com/dynamo/v1.1.1/digest/tokenspeed-day-0.md
description: Findings from the retrieved public document.
source_sha256: a2a792b347701ead544e1d1103d9c4d3e404d41f9a7e12c83a09a0564ef1df05
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo supports TokenSpeed as an inference backend for Kimi K2.5. Its OpenAI-compatible frontend handles routing, streaming, and cancellation. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/digest/tokenspeed-day-0.md)
- TokenSpeed's native C++ scheduler uses explicit state machines to manage request flow and cache operations. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/digest/tokenspeed-day-0.md)
