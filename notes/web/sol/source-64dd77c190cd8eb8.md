---
type: document
title: "SGLang Chat Processor"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/frontend-processor-fallback.md
description: Findings from the retrieved public document.
source_sha256: 6d75d041016d20aaa71fa085089873c5b848dd9c55636c55921c8a3b21356bb4
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo frontend can use SGLang’s tokenizer, chat templates, and parsers for chat completions, bypassing the default Rust preprocessor. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/frontend-processor-fallback.md)
- During streaming, the SGLang chat processor emits the first chunk immediately and uses a default interval of 20 tokens for subsequent detokenization. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/frontend-processor-fallback.md)
