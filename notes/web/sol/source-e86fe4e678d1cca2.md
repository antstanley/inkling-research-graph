---
type: document
title: "Request Plane"
resource: https://docs.nvidia.com/dynamo/v1.0.0/design-docs/communication-planes/request-plane.md
description: Findings from the retrieved public document.
source_sha256: 43e43820e6870a64a5c9d35d15bf0b8addcdece3175e93c183018c7de33b1853
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo offers direct TCP, broker-based NATS, and HTTP/2 for requests between services, with TCP as the default. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/design-docs/communication-planes/request-plane.md)
- Dynamo separates RPC traffic from KV cache events, so a deployment can send requests over TCP while distributing cache events through NATS. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/design-docs/communication-planes/request-plane.md)
