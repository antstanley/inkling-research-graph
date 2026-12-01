---
type: document
title: "Agents"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/agents.md
description: Findings from the retrieved public document.
source_sha256: 424388e5b50e9a381ceeb78a4fdb8c133e94d41c92b723997b44c933195e0203
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses per-request agent hints to order the KV router queue and select workers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/agents.md)
- Dynamo can prefill the predicted next-turn prefix on the same worker to warm its KV cache before the next request arrives. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/agents.md)
