---
type: document
title: "SGLang for Agentic Workloads"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/agents/sg-lang-for-agentic-workloads.md
description: Findings from the retrieved public document.
source_sha256: 4375f192299a2f29a6975c88ab08754495b920de136f4f60930287d6a2658a49
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When priority scheduling is enabled, SGLang serves higher-priority requests first and breaks ties by arrival time. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/agents/sg-lang-for-agentic-workloads.md)
- SGLang's experimental session control keeps subagent KV state outside the radix tree and frees it when the session closes or times out. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/agents/sg-lang-for-agentic-workloads.md)

## Extracted text segment 2

- The routing design keeps lead-agent requests load-balanced and pins multi-turn subagent sessions to one worker to keep its KV cache warm. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/agents/sg-lang-for-agentic-workloads.md)
- The example uses a single OpenCode configuration file to specify both the model and the provider endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/agents/sg-lang-for-agentic-workloads.md)
