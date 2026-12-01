---
type: document
title: "SGLang for Agentic Workloads"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/agentic-workloads.md
description: Findings from the retrieved public document.
source_sha256: 3e3f61d90d2dfb2a7f6b3d33f18df2e4e64aaa34355ab337c5b154e5a4fcae81
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When priority scheduling is enabled, SGLang orders queued requests by effective priority and breaks ties by arrival time. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/agentic-workloads.md)
- SGLang's experimental session control keeps subagent KV cache in dedicated slots outside the radix tree and frees it when the session closes or times out. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/agentic-workloads.md)

## Extracted text segment 2

- The Dynamo provider gives each OpenCode subagent a dedicated streaming session with sticky routing and an isolated KV cache. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/agentic-workloads.md)
- Primary agent requests remain load-balanced while each subagent’s conversation stays on a single worker with a warm KV cache. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/agentic-workloads.md)
