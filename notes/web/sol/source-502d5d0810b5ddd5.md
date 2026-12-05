---
type: document
title: "Distributed Runtime"
resource: https://docs.nvidia.com/dynamo/v1.0.2/design-docs/distributed-runtime.md
description: Findings from the retrieved public document.
source_sha256: 009fb652b00c3d3b17b0ca86903097e640d5523d3955753d222d0eae444c16f9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's distributed runtime enables components to communicate and coordinate across processes. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/distributed-runtime.md)
- Dynamo clients track available endpoint instances through backend-specific watchers. Kubernetes mode watches DynamoWorkerMetadata resources, while etcd mode watches a service key prefix. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/distributed-runtime.md)
