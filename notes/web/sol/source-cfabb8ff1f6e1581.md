---
type: document
title: "sampling : refactor + optimize penalties sampler by ggerganov · Pull Request #10803 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/10803
description: Findings from the retrieved public document.
source_sha256: 202ce41502fd975cb9bfe7ca37f267edf95a8cdc6b63e052f30c44fc299c8ec8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The refactor makes the penalties sampler's position configurable, so it can run after top-k has narrowed the set of candidate tokens. [Primary source](https://github.com/ggml-org/llama.cpp/pull/10803)
- The penalties sampler now maintains token frequencies across sampling steps, avoiding a rebuild for each token. [Primary source](https://github.com/ggml-org/llama.cpp/pull/10803)
