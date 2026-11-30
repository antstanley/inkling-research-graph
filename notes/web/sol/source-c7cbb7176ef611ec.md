---
type: document
title: "SGLang for Agentic Workloads"
resource: https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/agentic-workloads.md
description: Findings from the retrieved public document.
source_sha256: 9b026b2a7ca0a06de7a28d5bf314f0fb4d8e512c7322128b253b0c73b459be87
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- With priority scheduling enabled, SGLang serves queued requests by effective priority and breaks ties by arrival time. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/agentic-workloads.md)
- Dynamo’s experimental session control stores subagent KV state outside SGLang’s radix tree and releases it when the session closes or times out. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/agentic-workloads.md)

## Extracted text segment 2

- Requests from the primary agent are load-balanced across workers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/agentic-workloads.md)
- Each multi-turn subagent session stays on one worker so it can reuse that worker’s warm KV cache. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/agentic-workloads.md)
