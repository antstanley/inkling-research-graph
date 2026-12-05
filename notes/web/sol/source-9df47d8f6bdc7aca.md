---
type: document
title: "Backends - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/deepagents/backends
description: Findings from the retrieved public document.
source_sha256: d38b2f265c6ac42a799c5e0cedb744db0d12f7cd29a308c24e09678d988b5fb9
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The Deep Agents read_file tool returns supported image files as multimodal content blocks across all filesystem backends. [Primary source](https://docs.langchain.com/oss/python/deepagents/backends)
- The default Deep Agents filesystem backend uses checkpoints to preserve files across turns within a single thread. [Primary source](https://docs.langchain.com/oss/python/deepagents/backends)

## Extracted text segment 2

- StoreBackend persists files across threads using a LangGraph BaseStore supplied by the runtime. [Primary source](https://docs.langchain.com/oss/python/deepagents/backends)
- ContextHubBackend records filesystem writes and edits as commits in a LangSmith Context Hub repository. [Primary source](https://docs.langchain.com/oss/python/deepagents/backends)

## Extracted text segment 3

- CompositeBackend selects a storage backend for each file operation by matching the file path against configured prefixes. [Primary source](https://docs.langchain.com/oss/python/deepagents/backends)
- Binary offloading stores inline media in the backend and keeps content-addressed references in message history. [Primary source](https://docs.langchain.com/oss/python/deepagents/backends)

## Extracted text segment 4

- Starting in Deep Agents 0.5.2, namespace factories receive a LangGraph Runtime as their argument. [Primary source](https://docs.langchain.com/oss/python/deepagents/backends)
- Backend directory listings must include each entry’s path and sort entries by path for deterministic output. [Primary source](https://docs.langchain.com/oss/python/deepagents/backends)
