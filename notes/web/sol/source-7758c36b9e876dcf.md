---
type: document
title: "Router"
resource: https://docs.nvidia.com/dynamo/v1.0.1/components/router.md
description: Findings from the retrieved public document.
source_sha256: 7a6aa2ae7e875c3fca9b30c8752eecfa368d04aa603c1a7280ce618460196de4
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's KV Router weighs decode and prefill costs across workers and uses KV cache overlap to reduce redundant computation. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/components/router.md)
- The KV Router uses etcd for dynamic model discovery to track worker instances and their KV cache states. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/components/router.md)
