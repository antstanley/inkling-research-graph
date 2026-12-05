---
type: document
title: "HiCache"
resource: https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/hi-cache.md
description: Findings from the retrieved public document.
source_sha256: 1c07c7a4575e58a8f1bafd47d8df0e2f45b3db2d287b008a019909809824a3ff
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- SGLang HiCache extends RadixAttention by moving KV cache pages among GPU HBM, host memory, and optional external storage. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/hi-cache.md)
- For each request, Dynamo queries its worker-event index and the shared Mooncake pool in parallel. If the pool query fails, Dynamo scores workers using only the index. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/hi-cache.md)
