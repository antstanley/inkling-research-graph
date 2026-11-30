---
type: document
title: "ThunderAgent Scheduler Reference"
resource: https://docs.nvidia.com/dynamo/dev/reference/components/thunder-agent-scheduler.md
description: Findings from the retrieved public document.
source_sha256: 1edabc746af556e6d7a61d665c298642c5c34d9472217e362cf348329889efba
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- With SGLang HiCache enabled, ThunderAgent adds each worker's published GPU KV capacity and host HiCache capacity to calculate its retention budget. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/thunder-agent-scheduler.md)
- ThunderAgent skips program admission and pause and resume controls for requests that lack a session identity. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/thunder-agent-scheduler.md)
