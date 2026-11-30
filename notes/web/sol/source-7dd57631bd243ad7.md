---
type: document
title: "Interrupts - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/langgraph/interrupts
description: Findings from the retrieved public document.
source_sha256: c84941f7db1c6f4464324dcd121639fc89a11004708c0660c3f4223ff9ad683c
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- LangGraph saves the current graph state when an interrupt pauses execution to wait for external input. [Primary source](https://docs.langchain.com/oss/python/langgraph/interrupts)
- When execution resumes, LangGraph restarts the interrupted node from the beginning, rerunning any code before the interrupt. [Primary source](https://docs.langchain.com/oss/python/langgraph/interrupts)

## Extracted text segment 2

- LangGraph restarts an interrupted node from the beginning when execution resumes, so code before the interrupt runs again. [Primary source](https://docs.langchain.com/oss/python/langgraph/interrupts)
- A LangGraph interrupt inside a tool lets a reviewer approve or edit the tool call before it executes. [Primary source](https://docs.langchain.com/oss/python/langgraph/interrupts)

## Extracted text segment 3

- LangGraph pauses execution at an interrupt call by raising a special exception. [Primary source](https://docs.langchain.com/oss/python/langgraph/interrupts)
- When LangGraph resumes a node, it restarts from the beginning and matches interrupt calls to the task’s saved resume values by position. [Primary source](https://docs.langchain.com/oss/python/langgraph/interrupts)
