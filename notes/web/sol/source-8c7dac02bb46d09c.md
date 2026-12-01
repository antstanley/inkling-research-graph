---
type: document
title: "vLLM Chat Processor"
resource: https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm/frontend-processor-fallback.md
description: Findings from the retrieved public document.
source_sha256: 6b4762776b04e5518a2a45617764d4bd2b23e1260233418e1a8c3e353b437b1a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s frontend can use vLLM’s tokenizer, chat templates, tool call parser, and reasoning parser in place of its Rust preprocessor for chat completions. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm/frontend-processor-fallback.md)
- The reasoning parser puts text from think tags in the reasoning_content field and regular response text in the content field. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm/frontend-processor-fallback.md)
