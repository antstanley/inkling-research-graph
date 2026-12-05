---
type: document
title: "Router"
resource: https://docs.nvidia.com/dynamo/v1.1.0/components/router.md
description: Findings from the retrieved public document.
source_sha256: d077579542609d2cd668012a23d2347367e1840bd24c12206a58613ed1954d2d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo KV Router weighs decode and prefill costs across workers and uses KV cache overlap to reduce redundant computation. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router.md)
- The Dynamo KV Router uses etcd for dynamic model discovery to track worker instances and their KV cache states. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router.md)
