---
type: document
title: "Using the Dynamo Frontend"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/using-the-dynamo-frontend.md
description: Findings from the retrieved public document.
source_sha256: e1f15ae16578f9c2621895f14f23373c2572c81e04f5b6be4e1b82da8607d4eb
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo Frontend routes each request to the worker it estimates is most likely to have the prompt's KV cache prefix. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/using-the-dynamo-frontend.md)
- Workers publish KV cache events so the router can track which cache blocks each worker holds. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/using-the-dynamo-frontend.md)
