---
type: document
title: "Define and update state - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/langgraph/graph-api-state
description: Findings from the retrieved public document.
source_sha256: 71aa42d1496a491aab1c60cff54d6b246726f25cede2415ebbafd2ccbc89a3d1
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- LangGraph lets each state key use its own reducer to determine how node updates are applied. [Primary source](https://docs.langchain.com/oss/python/langgraph/graph-api-state)
- StateGraph can use separate input and output schemas while nodes communicate through an internal schema. [Primary source](https://docs.langchain.com/oss/python/langgraph/graph-api-state)

## Extracted text segment 2

- LangGraph values streaming includes private state channels by default, even when the output schema excludes them from the result returned by invoke. [Primary source](https://docs.langchain.com/oss/python/langgraph/graph-api-state)
- LangGraph applies Pydantic runtime validation only to the inputs of the graph's first node. [Primary source](https://docs.langchain.com/oss/python/langgraph/graph-api-state)
