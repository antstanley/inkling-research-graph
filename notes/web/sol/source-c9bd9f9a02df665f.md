---
type: document
title: "Discovery Plane"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/discovery-plane.md
description: Findings from the retrieved public document.
source_sha256: a2f43e52dc4ac0ebad8259dca62a21f4b56468e7a286a3e3bd1f4c387b4448f1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo workers register their endpoints at startup so frontends can discover them automatically. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/discovery-plane.md)
- When an etcd lease expires, the worker’s registered endpoints are removed automatically. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/discovery-plane.md)
