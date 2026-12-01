---
type: document
title: "Graceful Shutdown"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/fault-tolerance/graceful-shutdown.md
description: Findings from the retrieved public document.
source_sha256: f5826d8e414de4c803ac37969cee7548916fa47e3fa2833e1f36112ce939deaf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo removes endpoints from service discovery before the shutdown grace period begins. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/fault-tolerance/graceful-shutdown.md)
- When request migration is enabled, the Dynamo frontend automatically retries disconnected streams on healthy workers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/fault-tolerance/graceful-shutdown.md)
