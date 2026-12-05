---
type: document
title: "SGLang for Agentic Workloads"
resource: https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/agentic-workloads.md
description: Findings from the retrieved public document.
source_sha256: 0fdc048af7a483f2cc69ba974ca1a4c458141f4f926de2b21202f2f027ed14f5
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- With priority scheduling enabled, SGLang serves higher-priority requests first and breaks ties by arrival time. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/agentic-workloads.md)
- Dynamo's experimental session control keeps subagent KV state in dedicated SGLang slots outside the radix tree and frees it when the session closes or times out. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/agentic-workloads.md)

## Extracted text segment 2

- The primary agent runs without session control so its requests can be load-balanced. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/agentic-workloads.md)
- Subagent sessions are pinned to a single worker across turns, allowing them to reuse its warm KV cache. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/agentic-workloads.md)
