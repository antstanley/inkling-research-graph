---
type: document
title: "Disaggregated Serving"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: 0edb77930eb9c33bb1ca7581bbc11e0d7b051f0ea87bc4d619f1686dee0c85b1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses NIXL to move the KV cache directly between the prefill and decode GPUs while GPU forward passes continue serving other requests. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/disaggregated-serving.md)
- Dynamo discovers newly registered workers at runtime and includes them in routing decisions. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/disaggregated-serving.md)
