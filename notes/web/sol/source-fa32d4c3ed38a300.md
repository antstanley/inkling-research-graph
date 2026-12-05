---
type: document
title: "Dynamo Distributed Runtime"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/design-docs/distributed-runtime.md
description: Findings from the retrieved public document.
source_sha256: 27a915d036a561c648bfc3036a3a81c97f7bb1991b3db8ea953eb2092f36b4d3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's DistributedRuntime coordinates communication among components and supports service discovery through either etcd or native Kubernetes resources. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/design-docs/distributed-runtime.md)
- Dynamo clients watch for endpoint changes and send requests through the configured transport, which defaults to TCP. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/design-docs/distributed-runtime.md)
