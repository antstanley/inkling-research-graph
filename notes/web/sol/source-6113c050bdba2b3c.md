---
type: document
title: "Router"
resource: https://docs.nvidia.com/dynamo/v1.0.2/components/router.md
description: Findings from the retrieved public document.
source_sha256: 7f2046a4a4758ef4da98f316fdaa62ad5e3fa0eac5e7abb20d057c44fc4ee4ed
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo KV Router weighs decoding and prefill costs across workers and uses KV cache overlap to reduce redundant computation. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router.md)
- The KV Router uses etcd for dynamic model discovery to track worker instances and their KV cache states. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router.md)
