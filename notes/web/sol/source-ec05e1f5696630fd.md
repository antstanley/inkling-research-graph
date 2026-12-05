---
type: document
title: "server : output embeddings for all tokens when pooling = none by ggerganov · Pull Request #10861 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/10861
description: Findings from the retrieved public document.
source_sha256: 421c47fb51ecc4459ac05a002b72f162e6d007253673897462148d817829b6ab
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- With pooling disabled, the /embeddings endpoint returns one unnormalized embedding vector per input token. [Primary source](https://github.com/ggml-org/llama.cpp/pull/10861)
- The OpenAI-compatible /v1/embeddings endpoint returns an error when pooling is set to none. [Primary source](https://github.com/ggml-org/llama.cpp/pull/10861)
