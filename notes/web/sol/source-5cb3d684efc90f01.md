---
type: document
title: "Router Examples"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/components/router/router-examples.md
description: Findings from the retrieved public document.
source_sha256: 92927688df57f107d1c7ce78a462f3c4fe622e1426e5c49aa0bd029bc16a4527
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s Python KvPushRouter API lets callers override routing settings for individual requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/router/router-examples.md)
- Dynamo’s KV Router uses real-time events from backend workers to track which KV cache blocks each worker holds. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/router/router-examples.md)

## Extracted text segment 2

- Stored-block hashes include all tokens from the start of the sequence through the current block, enabling prefix matching across requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/router/router-examples.md)
- Dynamo's ZmqKvEventPublisher subscribes to an engine's ZMQ event stream and forwards KV cache events to NATS. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/router/router-examples.md)
