---
type: document
title: "llama : add `llama_vocab`, functions -> methods, naming by ggerganov · Pull Request #11110 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/11110
description: Findings from the retrieved public document.
source_sha256: 7a8540aa129db0969cb57e68042d8517c800517e8a1bb901af445736d8b09952
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The refactor makes llama_vocab public and updates the tokenization and sampler APIs to accept it. [Primary source](https://github.com/ggml-org/llama.cpp/pull/11110)
- The refactor moves tensor loading to src/llama-model.cpp and leaves src/llama.cpp primarily responsible for building graphs. [Primary source](https://github.com/ggml-org/llama.cpp/pull/11110)
