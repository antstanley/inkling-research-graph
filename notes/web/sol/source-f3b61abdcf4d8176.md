---
type: document
title: "Welcome to LMCache! | LMCache"
resource: https://docs.lmcache.ai/
description: Findings from the retrieved public document.
source_sha256: 2b9c5356c5bd76a82509200c96f6505bb0f29316f516cefb121e6aa4e5673763
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LMCache offloads KV caches from GPU memory to CPU memory, local storage, or remote backends so they can be reused across requests, sessions, and inference engine instances. [Primary source](https://docs.lmcache.ai/)
- LMCache can reuse cached KV blocks anywhere in a prompt and uses CacheBlend to selectively recompute tokens to recover generation quality. [Primary source](https://docs.lmcache.ai/)
