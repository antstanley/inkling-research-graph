---
type: document
title: "Dynamo Disaggregation: Separating Prefill and Decode for Enhanced Performance"
resource: https://docs.nvidia.com/dynamo/v-0-7-0/design-docs/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: fdf675d4c0f42d465e5ca1270bb8129c5ea9bc600b8487aa802354e9e1f4eb5c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo routes prefill to a remote engine only when the uncached prefill length exceeds a preset threshold and the remote queue depth is below a preset threshold. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/design-docs/disaggregated-serving.md)
- Dynamo uses NIXL to transfer the KV cache directly between the prefill and decode engines’ GPU memory while allowing the GPU to serve other requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/design-docs/disaggregated-serving.md)
