---
type: document
title: "Discovery Plane"
resource: https://docs.nvidia.com/dynamo/v1.0.1/design-docs/communication-planes/discovery-plane.md
description: Findings from the retrieved public document.
source_sha256: 8d31caad2e867f306fe0cd5e5f786b88bc6ef4ce9a4357bed72e3710ce114349
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo workers register their endpoints at startup so frontends can discover them automatically at runtime. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/communication-planes/discovery-plane.md)
- When an etcd lease expires, Dynamo automatically removes the worker's registered endpoints, and clients receive removal events and reroute traffic to healthy workers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/communication-planes/discovery-plane.md)
