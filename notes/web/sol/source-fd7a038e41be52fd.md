---
type: document
title: "KV Event Replay — Dynamo vs vLLM"
resource: https://docs.nvidia.com/dynamo/v1.1.0/components/router/kv-event-replay-dynamo-vs-v-llm.md
description: Findings from the retrieved public document.
source_sha256: 69d75fcf29a10ab8f176408b5ee7e1ce5612e9db3d5ed05675f9022575552944
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- vLLM's publisher scans its replay buffer linearly and streams the retained batches from the requested sequence number onward. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router/kv-event-replay-dynamo-vs-v-llm.md)
- Dynamo's local indexer can return a full RadixTree snapshot for initial synchronization or when the requested events have aged out of the buffer. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router/kv-event-replay-dynamo-vs-v-llm.md)
