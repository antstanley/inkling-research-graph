---
type: document
title: "Agents - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/langchain/agents
description: Findings from the retrieved public document.
source_sha256: 16ba5659f6f84c9f49e0f88181a008b2fdb674e3e835dba990744d2050283c54
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- A LangChain agent uses a model to call tools repeatedly until the task is complete. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)
- The agent harness supplies context when the model needs it for the task. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)
- Managed Deep Agents extends create_agent with built-in planning, file system tools, subagents, and memory. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)

## Extracted text segment 2

- LangChain agents use a checkpointer to preserve conversation history across turns that share a thread_id. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)
- LangChain supplies per-run context to tools and middleware at invocation time. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)
- Streaming exposes intermediate messages and tool activity during an agent run. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)

## Extracted text segment 3

- Summarization compresses an agent’s accumulated history before the model’s context window overflows. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)
- Delegation lets a main agent coordinate work across subagents, each with its own context. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)
- An agent can have an optional identifier when embedded as a subgraph in a multi-agent system. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)

## Extracted text segment 4

- LangChain’s retry middleware handles transient production failures at the infrastructure level, including rate limits, model timeouts, and temporary API errors. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)
- Guardrails intercept data in the agent loop and apply policies before tool results enter the model’s context. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)
- Human-in-the-loop middleware pauses execution at selected decision points so a reviewer can approve, edit, or reject a proposed action. [Primary source](https://docs.langchain.com/oss/python/langchain/agents)
