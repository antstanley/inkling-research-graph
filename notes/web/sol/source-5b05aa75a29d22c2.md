---
type: document
title: "Structured output - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/langchain/structured-output
description: Findings from the retrieved public document.
source_sha256: f74197b0a9a9551e20b065db60101646189f886cc81c33089d0d6d2f680153b7
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- LangChain stores the agent’s validated structured output under the structured_response key in its final state. [Primary source](https://docs.langchain.com/oss/python/langchain/structured-output)
- When a model lacks native structured output but supports tool calls, LangChain can use tool calling to produce structured data. [Primary source](https://docs.langchain.com/oss/python/langchain/structured-output)

## Extracted text segment 2

- In LangChain, tool_message_content lets developers customize the conversation history message generated alongside structured output. [Primary source](https://docs.langchain.com/oss/python/langchain/structured-output)
- When a model calls multiple structured output tools where one is expected, the agent sends error feedback in a ToolMessage and asks the model to retry. [Primary source](https://docs.langchain.com/oss/python/langchain/structured-output)
