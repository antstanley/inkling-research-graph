---
type: document
title: "Async subagents - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/deepagents/async-subagents
description: Findings from the retrieved public document.
source_sha256: b159d586f5050e260cf5e8015d5e62445fafd9fbf46f471a3a2bc21f83cd1e43
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- On Agent Server, async subagents notify their supervisor when they complete, fail, or need input. [Primary source](https://docs.langchain.com/oss/python/deepagents/async-subagents)
- The supervisor’s graph stores task metadata in a dedicated state channel separate from its message history. [Primary source](https://docs.langchain.com/oss/python/deepagents/async-subagents)

## Extracted text segment 2

- Fork mode gives the subagent a snapshot of the parent's conversation at launch, followed by the delegated task description. [Primary source](https://docs.langchain.com/oss/python/deepagents/async-subagents)
- Each active run uses one worker slot, so a supervisor running three subagent tasks concurrently requires four slots. [Primary source](https://docs.langchain.com/oss/python/deepagents/async-subagents)
