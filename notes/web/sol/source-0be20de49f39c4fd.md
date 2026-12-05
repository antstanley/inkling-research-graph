---
type: document
title: "Distributed Runtime"
resource: https://docs.nvidia.com/dynamo/v1.1.0/design-docs/distributed-runtime.md
description: Findings from the retrieved public document.
source_sha256: 117ed574d3abc26fb2d3795594a69be862fbf4dbf33410c615a09fa05ba4ae51
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's distributed runtime supports etcd and native Kubernetes as service discovery backends. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/distributed-runtime.md)
- Dynamo clients send requests over the configured transport after selecting an endpoint. TCP is the default. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/distributed-runtime.md)
