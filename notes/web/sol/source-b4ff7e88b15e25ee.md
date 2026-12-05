---
type: document
title: "llama.cpp/tools/perplexity at master · MrJackSpade/llama.cpp · GitHub"
resource: https://github.com/MrJackSpade/llama.cpp/tree/master/tools/perplexity
description: Findings from the retrieved public document.
source_sha256: aea91d9d4c4f90cd8df3fb3a7e0c575f795812a6888a6abaafdccd61e1f09ab5
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- llama.cpp primarily uses base-model perplexity to assess how much quantization degrades next-token prediction relative to FP16. [Primary source](https://github.com/MrJackSpade/llama.cpp/tree/master/tools/perplexity)
- The source's LLaMA 3 8B benchmark used the CUDA backend and ranked configurations by Kullback-Leibler divergence from FP16. [Primary source](https://github.com/MrJackSpade/llama.cpp/tree/master/tools/perplexity)
