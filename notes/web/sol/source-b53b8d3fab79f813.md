---
type: document
title: "Discovery Plane"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/discovery-plane.md
description: Findings from the retrieved public document.
source_sha256: eedbf0ab4fdec3590f4f4565807e3543653b6185f4d36a391bd80af3dbd2d36a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo workers register their endpoints at startup so frontends can discover them automatically at runtime. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/discovery-plane.md)
- When an etcd lease expires, Dynamo automatically removes the worker endpoints registered under that lease. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/discovery-plane.md)
