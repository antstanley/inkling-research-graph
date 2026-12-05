---
type: document
title: "Custom middleware - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/langchain/middleware/custom
description: Findings from the retrieved public document.
source_sha256: 464a98c9582d34d07430035c00b3c6cf2ee6dacb3c4ed4eda3a2e1c508e2f1df
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- LangChain runs node-style middleware hooks in sequence at predefined points in agent execution. [Primary source](https://docs.langchain.com/oss/python/langchain/middleware/custom)
- Wrap-style middleware hooks can skip the handler, call it once, or call it again to retry. [Primary source](https://docs.langchain.com/oss/python/langchain/middleware/custom)

## Extracted text segment 2

- LangChain places its built-in ToolCallTransformer first and caller-supplied transformers last. [Primary source](https://docs.langchain.com/oss/python/langchain/middleware/custom)
- LangChain's TracePolicy accepts functions that transform traced inputs and outputs and can omit a payload entirely. [Primary source](https://docs.langchain.com/oss/python/langchain/middleware/custom)

## Extracted text segment 3

- For Anthropic models, LangChain middleware can use cache control directives on structured content blocks to cache large system prompts. [Primary source](https://docs.langchain.com/oss/python/langchain/middleware/custom)
- LangChain's create_agent accepts a SystemMessage directly through its system_prompt parameter, which supports use cases such as cache control. [Primary source](https://docs.langchain.com/oss/python/langchain/middleware/custom)
