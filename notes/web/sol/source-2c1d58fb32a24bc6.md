---
type: document
title: "docs.nvidia.com"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/fault-tolerance/request-cancellation.md
description: Findings from the retrieved public document.
source_sha256: f3ccdb5242c6c564dc6835b2c299bc7948a5b10f06e973b1b94d5a8cf623c3d8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo lets workers end in-flight requests early to avoid spending compute on responses that are no longer needed. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/fault-tolerance/request-cancellation.md)
- When a parent request context is cancelled, Dynamo calls the same cancellation method on its linked child contexts in the order they were linked. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/fault-tolerance/request-cancellation.md)
