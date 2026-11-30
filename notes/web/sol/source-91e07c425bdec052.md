---
type: document
title: "Models - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/langchain/models
description: Findings from the retrieved public document.
source_sha256: 3ed886b2ebcfe18b2fcbd8f5f5c1cb49d59e213ed8b2c1ed796d6a25fb06066f
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- LangChain uses a shared model interface for direct calls and agent-based workflows. [Primary source](https://docs.langchain.com/oss/python/langchain/models)
- The LangChain documentation says most chat model integrations automatically retry failed API requests using exponential backoff. [Primary source](https://docs.langchain.com/oss/python/langchain/models)

## Extracted text segment 2

- The stream method returns an iterator that yields chunks as the model generates them. [Primary source](https://docs.langchain.com/oss/python/langchain/models)
- LangChain's batch_as_completed method can return results out of order and includes each result's input index so callers can restore the original order. [Primary source](https://docs.langchain.com/oss/python/langchain/models)

## Extracted text segment 3

- LangChain can return the original AI message together with the parsed structured output. [Primary source](https://docs.langchain.com/oss/python/langchain/models)
- LangChain can infer an agent's structured output strategy from whether the model supports native structured output. [Primary source](https://docs.langchain.com/oss/python/langchain/models)

## Extracted text segment 4

- Some providers let models call server-side tools and analyze their results within one conversational turn. [Primary source](https://docs.langchain.com/oss/python/langchain/models)
- LangChain’s in-memory rate limiter is thread-safe and can be shared by threads in the same process. [Primary source](https://docs.langchain.com/oss/python/langchain/models)
