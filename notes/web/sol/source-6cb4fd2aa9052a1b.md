---
type: document
title: "Human-in-the-loop - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/langchain/human-in-the-loop
description: Findings from the retrieved public document.
source_sha256: d7f123a732151b373379899f2913eec8fa147f951d82fe11e22f9c5c489c3354
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The middleware checks each agent tool call against a configurable policy to decide whether to pause for human review. [Primary source](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)
- Batched mode groups all calls requiring review in a model turn into one interrupt, while per-call mode gives each call its own interrupt. [Primary source](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)

## Extracted text segment 2

- In the per-call review example, the read tool runs immediately while the file-writing and SQL tools each raise a separate approval interrupt. [Primary source](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)
- LangGraph validates each review decision against the interrupt’s response schema before saving it. [Primary source](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)

## Extracted text segment 3

- The middleware inspects the model's response for tool calls and pauses for human review when a call requires it. [Primary source](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)
- When several actions are reviewed together, each action gets a decision in the order the actions appear in the interrupt. [Primary source](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)
