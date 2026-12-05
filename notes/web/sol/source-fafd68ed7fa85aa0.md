---
type: document
title: "Set up KV Cache Offloading"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/kv-cache-offloading/overview.md
description: Findings from the retrieved public document.
source_sha256: 6df50f044cd31b91c76902915507381b9d91f3960966db5ff10e9f5e03e1ffd6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- KV cache offloading lets workers retain more cache than GPU memory alone can hold by moving blocks to CPU memory or local disk. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-cache-offloading/overview.md)
- The guide verifies cache reuse by comparing time to first token and LMCache hit metrics across repeated requests with a shared prefix. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-cache-offloading/overview.md)
