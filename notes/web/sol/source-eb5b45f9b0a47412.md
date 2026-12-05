---
type: document
title: "Request Plane"
resource: https://docs.nvidia.com/dynamo/v1.0.1/design-docs/communication-planes/request-plane.md
description: Findings from the retrieved public document.
source_sha256: d95c001b4ead1b163ff913acac3b80802abfc34aff055480868445b8c131301d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses direct TCP connections by default for requests between services. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/communication-planes/request-plane.md)
- Dynamo can carry service requests over TCP while using NATS JetStream and an object store to persist KV cache events. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/communication-planes/request-plane.md)
