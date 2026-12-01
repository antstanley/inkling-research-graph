---
type: document
title: "Request Plane"
resource: https://docs.nvidia.com/dynamo/v1.1.0/design-docs/communication-planes/request-plane.md
description: Findings from the retrieved public document.
source_sha256: c535efe48527d25512f9fbe4c223c537fc217c7c2f0af12fe3fc7be652308242
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses direct TCP by default for requests between services. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/communication-planes/request-plane.md)
- Dynamo can send requests over TCP while using NATS JetStream and object storage to persist KV cache events for routing. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/communication-planes/request-plane.md)
