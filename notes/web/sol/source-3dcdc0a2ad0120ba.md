---
type: document
title: "How to use a custom store - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/custom-store
description: Findings from the retrieved public document.
source_sha256: f79c7d71d294ccc43eff6a9cd02a20e02803a22b5126c9718d9f25c88c853f27
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LangSmith deployments can replace the default Postgres memory store with a custom BaseStore that uses a different backend or supports specialized search. [Primary source](https://docs.langchain.com/langsmith/custom-store)
- The LangSmith server uses the configured async context manager to open and close the custom store connection during the application lifecycle. [Primary source](https://docs.langchain.com/langsmith/custom-store)
