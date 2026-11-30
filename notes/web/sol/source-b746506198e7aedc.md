---
type: document
title: "SGLang for Agentic Workloads"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/agents-on-sg-lang.md
description: Findings from the retrieved public document.
source_sha256: b37626854260b44a2920ca0a65f550a57a013ba851fe71cda713d8f02d6d6be0
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When priority scheduling is enabled, SGLang processes queued requests in order of effective priority and uses arrival time to break ties. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/agents-on-sg-lang.md)
- SGLang session control stores subagent KV cache in dedicated slots outside the radix tree and releases it when the session closes or times out. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/agents-on-sg-lang.md)

## Extracted text segment 2

- Each request resets the streaming session’s idle timeout. When the timeout expires, the worker frees the session’s KV cache. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/agents-on-sg-lang.md)
- The Dynamo provider gives each OpenCode subagent a separate streaming session and routes its subsequent turns to the same worker. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/agents-on-sg-lang.md)
