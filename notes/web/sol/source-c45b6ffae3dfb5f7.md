---
type: document
title: "Using HiCache"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/hi-cache.md
description: Findings from the retrieved public document.
source_sha256: 20a2d64afe2bfb9c0eb610b45d6bbecd9015d675a294aad83fc73a73d97c33e9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- SGLang HiCache extends RadixAttention with a KV cache that moves pages among GPU memory, host memory, and optional external storage. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/hi-cache.md)
- Dynamo clears its shared-pool index when it detects an event sequence gap, preventing stale cache hits. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/hi-cache.md)

## Extracted text segment 2

- Dynamo checks physical keys for exact matches when Mooncake metadata lacks SGLang logical group IDs. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/hi-cache.md)
- The router's shared-cache hit rate measures the fraction of request blocks found in the shared pool. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/hi-cache.md)
