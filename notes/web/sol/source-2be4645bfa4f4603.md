---
type: document
title: "vLLM Chat Processor"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/frontend-processor-fallback.md
description: Findings from the retrieved public document.
source_sha256: 4a7edfe21f70ed60fb5bcfee87a9e56eabbf4c423b3403c2ef33d64dc0bce3e1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The vLLM chat processor handles preprocessing and postprocessing in the Dynamo frontend using vLLM's tokenizer, chat templates, and parsers. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/frontend-processor-fallback.md)
- The reasoning parser places text inside think tags in the reasoning_content field and ordinary response text in the content field. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/frontend-processor-fallback.md)
