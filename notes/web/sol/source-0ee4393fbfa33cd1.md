---
type: document
title: "Dynamo Disaggregation: Separating Prefill and Decode for Enhanced Performance"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/design-docs/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: 14e1dff2ec410060ee70557a9d710e23082fd2dd5735aece1f58ca23ba9f655c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo routes prefill to a remote engine when the uncached prefill length exceeds a configured threshold and the remote queue depth is below a separate threshold. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/design-docs/disaggregated-serving.md)
- Dynamo uses NIXL to transfer the KV cache directly between the prefill and decode engines’ GPU memory while the GPU continues serving other requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/design-docs/disaggregated-serving.md)
