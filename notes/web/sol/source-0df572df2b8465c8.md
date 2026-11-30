---
type: document
title: "Subagent streaming - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/deepagents/frontend/subagent-streaming
description: Findings from the retrieved public document.
source_sha256: ed510dd7f416c70a7e4d31bc228de0dc9ee840c99b46384ba0de34b5ac3cf1d1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The LangChain v1 SDK keeps coordinator messages on the root stream and exposes specialist subagents through discovery snapshots. [Primary source](https://docs.langchain.com/oss/python/deepagents/frontend/subagent-streaming)
- The documented chat layout uses the spawning tool call ID to place each specialist card under the coordinator message that delegated the work. [Primary source](https://docs.langchain.com/oss/python/deepagents/frontend/subagent-streaming)
