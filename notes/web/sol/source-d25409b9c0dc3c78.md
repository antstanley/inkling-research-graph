---
type: document
title: "Disaggregated Serving | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/disaggregated-serving
description: Findings from the retrieved public document.
source_sha256: aa303f4fdf1d0e7f0bbe000b88ed1b0ff74ab13938cb65b811268c1253dc1973
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses NIXL to move the KV cache directly between prefill and decode GPU memory while GPU forward passes continue serving other requests. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/disaggregated-serving)
- Dynamo allows operators to add or remove prefill and decode workers at runtime, and its router automatically discovers newly registered workers. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/disaggregated-serving)
