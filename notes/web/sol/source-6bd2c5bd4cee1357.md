---
type: document
title: "Agent Tracing"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/agents/agent-tracing.md
description: Findings from the retrieved public document.
source_sha256: 7119f1d7a0faf55da7640ca380c750e6f9acf1876ac28e88d828adbe7e16403d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo agent tracing records LLM serving metrics alongside session and trajectory identifiers for profiling. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/agents/agent-tracing.md)
- Dynamo writes tool start, completion, and error events from the agent harness to the same trace stream as LLM request records. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/agents/agent-tracing.md)

## Extracted text segment 2

- Dynamo emits a request-end trace event when the response stream completes or is dropped. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/agents/agent-tracing.md)
- Mooncake conversion assigns each replay row an absolute request-arrival time, allowing originally concurrent calls in the same trajectory to overlap during replay. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/agents/agent-tracing.md)
