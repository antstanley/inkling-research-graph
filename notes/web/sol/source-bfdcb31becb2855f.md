---
type: document
title: "Memory overview - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/concepts/memory
description: Findings from the retrieved public document.
source_sha256: a18cb6fc7bdee47f9f8132738f93324ec5f3c85338708bbf1d9e09cfb80f5e01
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- LangGraph saves an agent’s short-term memory in checkpoints scoped to each conversation thread. [Primary source](https://docs.langchain.com/oss/python/concepts/memory)
- LangGraph uses custom namespaces to store long-term memory that agents can recall across conversations and sessions. [Primary source](https://docs.langchain.com/oss/python/concepts/memory)

## Extracted text segment 2

- LangGraph stores long-term memories as JSON documents and identifies each memory by its namespace and key. [Primary source](https://docs.langchain.com/oss/python/concepts/memory)
- LangGraph supports searching across memory namespaces using content filters. [Primary source](https://docs.langchain.com/oss/python/concepts/memory)
