---
type: document
title: "Graceful Shutdown"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/fault-tolerance/graceful-shutdown.md
description: Findings from the retrieved public document.
source_sha256: 1abb1e44927bb0d53d982ac5608db7fbda7ce5fdb291fe35373b1eeb28a4b7c8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo immediately invalidates endpoints during shutdown to stop them from accepting new requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/fault-tolerance/graceful-shutdown.md)
- Dynamo decode workers shut down immediately when request migration is enabled, allowing healthy workers to take over in-flight requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/fault-tolerance/graceful-shutdown.md)
