---
type: document
title: "Dynamo Disaggregation: Separating Prefill and Decode for Enhanced Performance"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: c1ccecf24c9f173d7dd05e7e3c440e67239fa90a6bcc70a16d95ee8d78689680
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo assigns prefill and decoding to separate engines so hardware can be allocated according to each phase’s compute and memory demands. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/disaggregated-serving.md)
- Dynamo uses NIXL to move the KV cache directly between the prefill and decode engines’ GPU memory while GPU forward passes continue serving other requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/disaggregated-serving.md)
