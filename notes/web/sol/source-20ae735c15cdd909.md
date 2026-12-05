---
type: document
title: "Configure model providers for Engine on self-hosted and BYOC - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/engine-self-hosted-model-providers
description: Findings from the retrieved public document.
source_sha256: 5dbaeffce37a3569ed0e1e70503646a047e9bbe5d1761a616b3d2a9efa149c76
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When Engine uses an organization's own model providers, it sends requests directly from the organization's cluster. [Primary source](https://docs.langchain.com/langsmith/engine-self-hosted-model-providers)
- Engine's connection test checks access to each model it uses on the selected provider by sending a small request. [Primary source](https://docs.langchain.com/langsmith/engine-self-hosted-model-providers)

## Extracted text segment 2

- LangSmith Engine tests a model gateway by sending a request for each configured API and reporting whether each request succeeded. [Primary source](https://docs.langchain.com/langsmith/engine-self-hosted-model-providers)
- According to the documentation, LLM auth proxy tokens last five minutes, and Engine requests a replacement before the current token expires. [Primary source](https://docs.langchain.com/langsmith/engine-self-hosted-model-providers)
