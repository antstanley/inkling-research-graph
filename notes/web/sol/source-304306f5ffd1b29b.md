---
type: document
title: "llama : speed-up grammar sampling · Issue #4218 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/issues/4218
description: Findings from the retrieved public document.
source_sha256: 5b480445033a4dabf4511ce1d940f8a395a7400b3cfe0090939fb36454e1e0e8
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- A contributor reported that grammar-constrained generation for an OCaml-like language exceeded 400 seconds per token as output approached 300 tokens. [Primary source](https://github.com/ggml-org/llama.cpp/issues/4218)
- The contributor reported that the number of grammar stacks reached about 800,000 for their grammar. [Primary source](https://github.com/ggml-org/llama.cpp/issues/4218)

## Extracted text segment 2

- The source reports that grammar-constrained generation slowed to more than 400 seconds per token near the 300-token mark in one test. [Primary source](https://github.com/ggml-org/llama.cpp/issues/4218)
- The source describes llama.cpp's grammar parser as a top-down backtracking parser with exponential worst-case behavior. [Primary source](https://github.com/ggml-org/llama.cpp/issues/4218)
