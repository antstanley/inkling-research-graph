---
type: document
title: "SGLang for Agentic Workloads"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/agents/sg-lang-for-agentic-workloads.md
description: Findings from the retrieved public document.
source_sha256: 9b026b2a7ca0a06de7a28d5bf314f0fb4d8e512c7322128b253b0c73b459be87
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When priority scheduling is enabled, SGLang serves higher-priority requests first and breaks ties by arrival time. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/agents/sg-lang-for-agentic-workloads.md)
- Experimental session control stores subagent KV data outside the radix tree and releases it when the session closes or times out. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/agents/sg-lang-for-agentic-workloads.md)

## Extracted text segment 2

- The primary agent runs without session control, which allows its requests to be load-balanced. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/agents/sg-lang-for-agentic-workloads.md)
- Subagent sessions are pinned to one worker across turns so the conversation can reuse a warm KV cache. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/agents/sg-lang-for-agentic-workloads.md)
