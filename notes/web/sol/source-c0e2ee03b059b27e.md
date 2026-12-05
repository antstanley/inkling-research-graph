---
type: document
title: "KV Router"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/components/router.md
description: Findings from the retrieved public document.
source_sha256: b57119146bf85cdbdf918a23128ebf4a9718a2b3da086a7ef78377b6a1756336
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo KV Router scores each worker by adding its projected active decoding blocks to a weighted estimate of the prefill blocks it would need to compute. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/router.md)
- By default, the router uses KV cache events from workers to track cached blocks across the deployment and determine cache overlap. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/router.md)
