---
type: document
title: "Dynamo Disaggregation: Separating Prefill and Decode for Enhanced Performance"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: ef48f6bfbeb21c61159eb27735aed58beaa3809afda56b4d669f92a26169c0af
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses NIXL to move the KV cache directly between prefill and decode GPU memory while GPU forward passes continue serving other requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/disaggregated-serving.md)
- Dynamo supports adding and removing prefill and decode workers while the system is running. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/disaggregated-serving.md)
