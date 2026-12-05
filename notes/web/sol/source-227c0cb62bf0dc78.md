---
type: document
title: "Inkling 2 Mini on vLLM: Day-0 Support for a Looped Model | vLLM Blog"
resource: https://vllm.ai/blog/2026-11-20-inkling2-mini
description: Findings from the retrieved public document.
source_sha256: 8c650dcb5ed5c12fa44c3399a8fd85e519fcc1760520f02668828191fa08a866
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Inkling 2 Mini runs its 12 core layers three times per token, reusing the same weights on each pass. [Primary source](https://vllm.ai/blog/2026-11-20-inkling2-mini)
- The source reports testing vLLM's accuracy on a needle-in-a-haystack task at context lengths up to one million tokens. [Primary source](https://vllm.ai/blog/2026-11-20-inkling2-mini)
