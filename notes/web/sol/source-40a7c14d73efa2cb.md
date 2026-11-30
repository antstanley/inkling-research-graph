---
type: document
title: "KV-Aware Routing"
resource: https://docs.nvidia.com/dynamo/dev/cli/kv-aware-routing/overview.md
description: Findings from the retrieved public document.
source_sha256: 80de4e83f7ab3cd19c6674edd621e6cfb80ffbf7d382cf3c1c08f70612aba3e5
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo routes each request to the worker most likely to have its KV cache, reducing redundant prefill computation. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/kv-aware-routing/overview.md)
- Dynamo workers publish KV cache events over ZMQ by default so the frontend can track what each worker has cached. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/kv-aware-routing/overview.md)
