---
type: document
title: "Inkling 2 Mini"
resource: https://docs.nvidia.com/dynamo/dev/recipes/inkling-2-mini.md
description: Findings from the retrieved public document.
source_sha256: a48ad65fcda7a1e4d297a3b09ff8a1a026877143f98c26e5cdacab695ecdfb9c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo and SGLang recipes serve Inkling 2 Mini, a reasoning model that accepts text and images and generates text. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/inkling-2-mini.md)
- Disaggregated serving uses session affinity in its KV-aware routing, and the prefill worker publishes KV events. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/inkling-2-mini.md)
- Every worker in the documented B200 and VR200 recipes uses two-way tensor and expert parallelism because the NVFP4 expert kernel requires expert parallelism. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/inkling-2-mini.md)
