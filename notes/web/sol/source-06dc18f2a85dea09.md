---
type: document
title: "A2A endpoint in Agent Server - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/server-a2a
description: Findings from the retrieved public document.
source_sha256: d494976560b633d2162313b2f6ecf6a8f9fbb0a5aa45dfed564483daac6524e1
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Agent Server supports the A2A v1.0 JSON-RPC binding and accepts four legacy v0.3 method names. [Primary source](https://docs.langchain.com/langsmith/server-a2a)
- Agent Server maps the A2A context identifier to a LangSmith thread identifier so traces for one conversation share a thread. [Primary source](https://docs.langchain.com/langsmith/server-a2a)

## Extracted text segment 2

- The LangGraph example simulates a multi-turn conversation between two agents that exchange JSON-RPC messages over A2A. [Primary source](https://docs.langchain.com/langsmith/server-a2a)
- Agent Server uses the A2A contextId as the thread_id so LangSmith groups traces from participating agents in one thread. [Primary source](https://docs.langchain.com/langsmith/server-a2a)

## Extracted text segment 3

- Agent Server requires the TCK on every CI build. CI fails when a new failure appears or a listed failure starts passing. [Primary source](https://docs.langchain.com/langsmith/server-a2a)
- Setting disable_a2a to true in langgraph.json disables the A2A endpoint. [Primary source](https://docs.langchain.com/langsmith/server-a2a)
