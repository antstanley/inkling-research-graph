---
type: document
title: "thinkingmachines/Inkling-2-Mini — vLLM serving recipe"
resource: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini.md
description: Findings from the retrieved public document.
source_sha256: 1e8c7efa914d2e8c020b5570f4b7294d18cf449fd4ea71e4393796805c8071d2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Inkling 2 Mini processes each token through its core three times, reusing the same weights on each pass. [Primary source](https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini.md)
- The vLLM guide reports about 20 concurrent 128K-token sessions at 100 tokens per second per user on one GPU. [Primary source](https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini.md)
