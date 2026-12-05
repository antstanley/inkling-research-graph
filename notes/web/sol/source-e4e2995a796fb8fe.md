---
type: document
title: "Self-hosted Agent Server environment variables - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/env-var-self-hosted
description: Findings from the retrieved public document.
source_sha256: e52019df6d0746a120e0be4a839e73e1ba28c87481dfce0a2bf86098dea5a7a1
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Agent Server requeues background runs after retriable failures and resumes them from their last saved checkpoint. [Primary source](https://docs.langchain.com/langsmith/env-var-self-hosted)
- The documentation says that starting with Agent Server v0.19.0rc1, Redis Streams retains streaming events for every run regardless of the FF_OPTIMIZED_STREAMING setting. [Primary source](https://docs.langchain.com/langsmith/env-var-self-hosted)

## Extracted text segment 2

- Agent Server limits how many runs each queue worker executes concurrently, while API servers handle requests and scale independently. [Primary source](https://docs.langchain.com/langsmith/env-var-self-hosted)
- Agent Server instances can share a Redis instance by using distinct key prefixes. [Primary source](https://docs.langchain.com/langsmith/env-var-self-hosted)
