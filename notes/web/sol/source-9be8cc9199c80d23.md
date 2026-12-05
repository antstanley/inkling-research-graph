---
type: document
title: "Sidecar Backends"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/sidecar-backends.md
description: Findings from the retrieved public document.
source_sha256: 1185590372009b7afcae1b048240bb5a32af6f4a02e6a4651f4f09a0cdbcf45b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A Dynamo sidecar forwards frontend requests to the inference engine over its native gRPC API and streams the responses back. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/sidecar-backends.md)
- The Dynamo sidecar and inference engine run in the same Kubernetes worker pod and communicate over loopback or a Unix socket. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/sidecar-backends.md)
