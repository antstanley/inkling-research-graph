---
type: document
title: "KV Event Replay — Dynamo vs vLLM"
resource: https://docs.nvidia.com/dynamo/v1.0.0/components/router/kv-event-replay-dynamo-vs-v-llm.md
description: Findings from the retrieved public document.
source_sha256: da4bf8f10bf6b6f932e46026b1d5bdcc903b1b8572e4f8e27cc22af39cbf9df7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo and vLLM consumers detect missed KV cache events by comparing each incoming event ID with the last one they processed. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/router/kv-event-replay-dynamo-vs-v-llm.md)
- Dynamo can send a full RadixTree snapshot as synthetic events to initialize a consumer or recover from a gap older than its replay buffer. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/router/kv-event-replay-dynamo-vs-v-llm.md)
