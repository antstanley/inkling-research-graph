---
type: document
title: "Deploy other frameworks - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/deploy-other-frameworks
description: Findings from the retrieved public document.
source_sha256: 2810c794986a19e4f366dbda60f6f7eefbb45abf837c8803461b523317ddfe4f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The guide shows how to deploy agents built with third-party frameworks to LangSmith Agent Server by wrapping them with the LangGraph Functional API. [Primary source](https://docs.langchain.com/langsmith/deploy-other-frameworks)
- Agent Server passes saved state from earlier turns on the same thread to the agent entrypoint when it starts a run. [Primary source](https://docs.langchain.com/langsmith/deploy-other-frameworks)

## Extracted text segment 2

- LangGraph preserves conversation history across turns on the same thread when the entry point saves the updated history. [Primary source](https://docs.langchain.com/langsmith/deploy-other-frameworks)
- LangSmith traces display agent invocations, tool calls, and interactions with language models. [Primary source](https://docs.langchain.com/langsmith/deploy-other-frameworks)
