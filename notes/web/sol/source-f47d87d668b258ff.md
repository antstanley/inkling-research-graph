---
type: document
title: "Memory - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/langgraph/add-memory
description: Findings from the retrieved public document.
source_sha256: c7a89a55f3d6e713ee0b57cf6ccfe1b2a6cdab84f32688dde7d7a385d7c1925b
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- LangGraph uses thread-level short-term memory to retain context across turns in a conversation. [Primary source](https://docs.langchain.com/oss/python/langgraph/add-memory)
- LangGraph uses long-term memory to retain user-specific or application-specific data across conversations. [Primary source](https://docs.langchain.com/oss/python/langgraph/add-memory)

## Extracted text segment 2

- When a graph is compiled with a store, LangGraph automatically makes that store available to its node functions. [Primary source](https://docs.langchain.com/oss/python/langgraph/add-memory)
- The LangGraph documentation recommends a database-backed store for production deployments. [Primary source](https://docs.langchain.com/oss/python/langgraph/add-memory)

## Extracted text segment 3

- LangGraph agents can retrieve items from the graph’s memory store based on semantic similarity. [Primary source](https://docs.langchain.com/oss/python/langgraph/add-memory)
- A LangGraph checkpointer preserves short-term state across turns in the same thread. [Primary source](https://docs.langchain.com/oss/python/langgraph/add-memory)

## Extracted text segment 4

- The LangGraph trimming example sends a shortened message list to the model while preserving the full message history in graph state. [Primary source](https://docs.langchain.com/oss/python/langgraph/add-memory)
- LangGraph can carry conversation context forward by using the existing summary as input when generating the next summary. [Primary source](https://docs.langchain.com/oss/python/langgraph/add-memory)

## Extracted text segment 5

- The checkpointer API can delete all checkpoints associated with a thread. [Primary source](https://docs.langchain.com/oss/python/langgraph/add-memory)
- Database-backed memory persistence requires migrations to prepare the schema before use. [Primary source](https://docs.langchain.com/oss/python/langgraph/add-memory)
