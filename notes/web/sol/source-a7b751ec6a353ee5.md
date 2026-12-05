---
type: document
title: "llama.cpp/docs/development/token_generation_performance_tips.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/docs/development/token_generation_performance_tips.md
description: Findings from the retrieved public document.
source_sha256: 41758d1630d9bf1978002311c9c46c1b699c24a3515588834ed0b1edc49d11ef
reading_scope: Extracted publisher prose
---

- llama prints cuBLAS diagnostics before inference to verify whether work is offloaded to the GPU. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/development/token_generation_performance_tips.md)
- The source identifies excessive CPU threading as a possible cause of slow token generation, even when a GPU is in use. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/development/token_generation_performance_tips.md)
- In the reported benchmark on an A6000 with a seven-core CPU and a 30B model quantized to 4 bits, GPU offloading yielded 9.1 tokens per second with four CPU threads and 8.7 with seven. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/development/token_generation_performance_tips.md)
