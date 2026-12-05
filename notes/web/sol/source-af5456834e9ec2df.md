---
type: document
title: "Dynamo Disaggregation: Separating Prefill and Decode for Enhanced Performance"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/design-docs/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: bb63a490180d8a9ea284da896022fc72afacdec98064638d96bc76930855f693
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo routes prefill to a remote engine when the uncached prefill length exceeds a configured threshold and the remote queue depth stays below a separate threshold. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/design-docs/disaggregated-serving.md)
- Dynamo uses NIXL to move the KV cache directly between the prefill and decode engines’ GPU memory. The nonblocking transfer lets the GPU continue serving other requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/design-docs/disaggregated-serving.md)
