---
type: document
title: "Graceful Shutdown"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance/graceful-shutdown.md
description: Findings from the retrieved public document.
source_sha256: 1c7ec465615ef08126721e27d993d3f4998206eccd0e0708583a0879a53cf0e5
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo removes endpoints from service discovery before a configurable grace period, then invalidates them to stop accepting new requests. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance/graceful-shutdown.md)
- When request migration is enabled, the Dynamo frontend automatically retries disconnected streams from failed workers on healthy workers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance/graceful-shutdown.md)
