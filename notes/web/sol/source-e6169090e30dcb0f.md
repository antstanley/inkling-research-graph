---
type: document
title: "Disaggregated Serving"
resource: https://docs.nvidia.com/dynamo/v1.0.2/design-docs/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: 2f0db740a813a4ee5b5f91d173d145ecef37e05fdc6ef11dc1e6d02de2c89b04
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses NIXL to transfer the KV cache directly between prefill and decode GPU memory while GPUs continue serving other requests. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/disaggregated-serving.md)
- Dynamo supports adding and removing prefill and decode workers while the service is running. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/disaggregated-serving.md)
