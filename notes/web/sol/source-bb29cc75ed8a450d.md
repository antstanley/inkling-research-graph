---
type: document
title: "Distributed Runtime"
resource: https://docs.nvidia.com/dynamo/v1.0.1/design-docs/distributed-runtime.md
description: Findings from the retrieved public document.
source_sha256: 6b3fd7df0c1ee5569ba8853220a55d82368fa6193a8a5117a945b579131f0141
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo supports service discovery through etcd or native Kubernetes resources. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/distributed-runtime.md)
- Dynamo sends requests to the selected endpoint over TCP by default, with HTTP and NATS available as alternatives. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/distributed-runtime.md)
