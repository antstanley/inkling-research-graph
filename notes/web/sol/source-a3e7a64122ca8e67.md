---
type: document
title: "Graceful Shutdown"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/fault-tolerance/graceful-shutdown.md
description: Findings from the retrieved public document.
source_sha256: 2a43c594853bc70e49d24de3e060da5aa040913faf47ffdb1286ad6511800147
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo immediately invalidates endpoints during shutdown to stop accepting new requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/fault-tolerance/graceful-shutdown.md)
- When request migration is enabled, Dynamo decode workers shut down immediately and transfer in-flight requests to healthy workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/fault-tolerance/graceful-shutdown.md)
