---
type: document
title: "vLLM Chat Processor"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/chat-processor.md
description: Findings from the retrieved public document.
source_sha256: 51f12c102ce9451bf6931c2f2fd5872347cef518050eb835cef4230a8d91cf47
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s vLLM chat processor handles preprocessing and postprocessing for chat completions in the frontend using vLLM’s own components. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/chat-processor.md)
- The reasoning parser puts text inside think tags in the reasoning_content field and regular text in the content field. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/chat-processor.md)
