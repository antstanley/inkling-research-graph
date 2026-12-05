---
type: document
title: "GGML Tips & Tricks · ggml-org/llama.cpp Wiki · GitHub"
resource: https://github.com/ggml-org/llama.cpp/wiki/GGML-Tips-&-Tricks
description: Findings from the retrieved public document.
source_sha256: 4a33c4cbbf95a117f6dafec120bb572e589c0c2795fa952b1e1bd85773b48394
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The patch limits the LLaMA computation graph to a single transformer layer. [Primary source](https://github.com/ggml-org/llama.cpp/wiki/GGML-Tips-&-Tricks)
- The patch exports the computation graph in DOT format for debugging whenever the past-token count is divisible by 45. [Primary source](https://github.com/ggml-org/llama.cpp/wiki/GGML-Tips-&-Tricks)
