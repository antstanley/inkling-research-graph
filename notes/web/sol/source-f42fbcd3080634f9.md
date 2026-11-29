---
type: document
title: "kv-cache : separate recurrent vs non-recurrent impl by ggerganov · Pull Request #12799 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/12799
description: Findings from the retrieved public document.
source_sha256: 437b4f609c0c5c6ab845d7d7a9e28681648d2d31b0b744289a4302c1c66a654f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The refactor aims to simplify the unified KV cache so features such as sliding window attention are easier to add. [Primary source](https://github.com/ggml-org/llama.cpp/pull/12799)
- The llama_context uses the abstract llama_memory_i interface, and llama_model::create_memory() creates a model-specific cache. [Primary source](https://github.com/ggml-org/llama.cpp/pull/12799)
