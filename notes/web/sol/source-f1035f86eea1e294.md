---
type: document
title: "lmdeploy/docs/en/inference/turbomind.md at main · InternLM/lmdeploy · GitHub"
resource: https://github.com/InternLM/lmdeploy/blob/main/docs/en/inference/turbomind.md
description: Findings from the retrieved public document.
source_sha256: ea8f1c483062e4de7b493783664311d52adf9789995c215d64a570be2d5cf457
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- TurboMind keeps an inference batch active throughout the serving process and reuses slots when requests finish generating tokens. [Primary source](https://github.com/InternLM/lmdeploy/blob/main/docs/en/inference/turbomind.md)
- TurboMind frees KV cache space by evicting the least recently used sequence and reusing its device memory for the new sequence. [Primary source](https://github.com/InternLM/lmdeploy/blob/main/docs/en/inference/turbomind.md)
