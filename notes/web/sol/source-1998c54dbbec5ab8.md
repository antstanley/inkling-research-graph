---
type: document
title: "Agents"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/agents.md
description: Findings from the retrieved public document.
source_sha256: 2975181f1ea9b689d1d3149e7fd5a3d27f4fa6983cfa9d18dfa579619de96328
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s frontend passes per-request agent hints to the KV router, which uses them to order queued requests and select workers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/agents.md)
- Dynamo reports that speculatively prefilling the predicted next-turn prefix on the same worker can cut time to first token by up to about threefold from the second turn onward in multiturn benchmarks. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/agents.md)
