---
type: document
title: "SGLang Chat Processor"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/chat-processor.md
description: Findings from the retrieved public document.
source_sha256: 1018618fa00a37acce07db71736501968b4d479556946fc0b0d06f0406242db2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's frontend can use SGLang to preprocess and postprocess chat completion requests. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/chat-processor.md)
- For DeepSeek V4 and V4.1 checkpoints identified by metadata, the processor prefers SGLang's recipe renderer when available, while an explicit chat template override takes precedence. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/chat-processor.md)
