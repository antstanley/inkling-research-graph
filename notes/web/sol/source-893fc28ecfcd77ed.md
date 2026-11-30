---
type: document
title: "Discovery Plane"
resource: https://docs.nvidia.com/dynamo/v1.0.0/design-docs/communication-planes/discovery-plane.md
description: Findings from the retrieved public document.
source_sha256: 581955333758344934c3ac93f8e8c27024560f230a2c685ffd33156866ccb8f3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo workers register their endpoints at startup, and frontends discover them automatically. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/design-docs/communication-planes/discovery-plane.md)
- When an etcd lease expires, Dynamo automatically removes the endpoints registered under that lease. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/design-docs/communication-planes/discovery-plane.md)
