---
type: document
title: "Streaming - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/langgraph/streaming
description: Findings from the retrieved public document.
source_sha256: 5ee400b3483a02849108edabc2a0ca60fc7bf7b890df653a24ab5ac84c5a5fd9
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- LangGraph offers synchronous and asynchronous methods that return streamed graph output as iterators. [Primary source](https://docs.langchain.com/oss/python/langgraph/streaming)
- LangGraph v2 uses the same StreamPart dictionary structure across streaming modes and subgraph settings. [Primary source](https://docs.langchain.com/oss/python/langgraph/streaming)

## Extracted text segment 2

- LangGraph’s messages mode streams language model tokens with metadata that identifies the originating node. [Primary source](https://docs.langchain.com/oss/python/langgraph/streaming)
- LangGraph’s tasks mode emits events when tasks start and finish, with information about the node, its results, and any errors. [Primary source](https://docs.langchain.com/oss/python/langgraph/streaming)

## Extracted text segment 3

- LangGraph v2 uses the same StreamPart output format across stream modes and for subgraph streaming. [Primary source](https://docs.langchain.com/oss/python/langgraph/streaming)
- By default, LangGraph v2 returns a GraphOutput object from invoke and ainvoke, with separate attributes for the output value and interrupts. [Primary source](https://docs.langchain.com/oss/python/langgraph/streaming)
