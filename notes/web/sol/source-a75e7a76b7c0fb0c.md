---
type: document
title: "Sandboxes - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/deepagents/sandboxes
description: Findings from the retrieved public document.
source_sha256: 4932a573ae2b921c95fb308eb89aa6e75061b05e24f0cc87154b6cd6258bbfb0
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Deep Agents sandbox backends isolate the agent’s execution environment from the host system. [Primary source](https://docs.langchain.com/oss/python/deepagents/sandboxes)
- In the default thread-scoped configuration, each conversation has a dedicated sandbox that later turns in the same thread reuse. [Primary source](https://docs.langchain.com/oss/python/deepagents/sandboxes)

## Extracted text segment 2

- All threads for a given assistant share one sandbox, so files, installed packages, and cloned repositories persist across conversations. [Primary source](https://docs.langchain.com/oss/python/deepagents/sandboxes)
- In the sandbox-as-tool pattern, the agent runs on a local machine or server and uses provider APIs to execute code in a remote sandbox. [Primary source](https://docs.langchain.com/oss/python/deepagents/sandboxes)

## Extracted text segment 3

- Sandbox providers implement execute(), and BaseSandbox uses that method to run scripts for filesystem operations. [Primary source](https://docs.langchain.com/oss/python/deepagents/sandboxes)
- Application code moves files between the host and the sandbox through the provider’s native file transfer APIs. [Primary source](https://docs.langchain.com/oss/python/deepagents/sandboxes)

## Extracted text segment 4

- The source explains that a sandbox isolates code execution from the host system while the agent remains susceptible to context injection. [Primary source](https://docs.langchain.com/oss/python/deepagents/sandboxes)
- The source recommends handling authentication in tools that run on the host so credentials stay outside the sandbox. [Primary source](https://docs.langchain.com/oss/python/deepagents/sandboxes)
