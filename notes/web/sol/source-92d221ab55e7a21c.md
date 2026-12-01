---
type: document
title: "SGLang Chat Processor"
resource: https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/chat-processor.md
description: Findings from the retrieved public document.
source_sha256: e33a7d860a0615648e10bb59e56c6dfa4324726be4ea808295b53a48133a4b10
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s SGLang chat processor uses SGLang’s tokenizer, chat templates, and parsers to handle preprocessing and postprocessing in the frontend. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/chat-processor.md)
- The reasoning parser puts text inside think tags into the reasoning_content field and regular response text into the content field. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/chat-processor.md)
