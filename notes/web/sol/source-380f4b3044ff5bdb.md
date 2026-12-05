---
type: document
title: "Router"
resource: https://docs.nvidia.com/dynamo/v1.0.0/components/router.md
description: Findings from the retrieved public document.
source_sha256: 3748cdb320c043cb5f3e58e1cddf8ec757fe0d1019fb013c93b8edc09c316a81
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's KV Router weighs decoding and prefill costs across workers and uses KV cache overlap to reduce redundant computation. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/router.md)
- Dynamo's KV Router uses dynamic model discovery through etcd to track workers and their KV cache states. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/router.md)
