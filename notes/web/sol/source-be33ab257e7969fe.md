---
type: document
title: "Interpreters - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/deepagents/interpreters
description: Findings from the retrieved public document.
source_sha256: 5da359845d8539e70bd77224b3b6551d49f785b0ae45c9136b1bdbc58268fe83
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Deep Agents interpreters run code in memory within the agent loop and return selected results to the model. [Primary source](https://docs.langchain.com/oss/python/deepagents/interpreters)
- By default, the interpreter retains its state across turns within the same conversation thread. [Primary source](https://docs.langchain.com/oss/python/deepagents/interpreters)

## Extracted text segment 2

- In thread mode, CodeInterpreterMiddleware saves interpreter state after each agent turn and restores it before the next turn. [Primary source](https://docs.langchain.com/oss/python/deepagents/interpreters)
- The interpreter runs JavaScript in QuickJS compiled to WebAssembly, which isolates guest memory from the host process’s memory. [Primary source](https://docs.langchain.com/oss/python/deepagents/interpreters)
