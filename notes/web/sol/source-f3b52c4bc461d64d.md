---
type: document
title: "batch: migrate speculative, mtmd and server to batch_ext by ngxson · Pull Request #29385 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/29385
description: Findings from the retrieved public document.
source_sha256: 4d6a0f03b6577e583e3ea0393293563e0a4f6fa28908e053b2f49a93b40b62c5
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The change introduces common_batch as a wrapper that exposes getter functions for llama_batch_ext. [Primary source](https://github.com/ggml-org/llama.cpp/pull/29385)
- A reviewer reported no regressions against master in tests covering text, vision, embeddings, MTP, and DFlash. [Primary source](https://github.com/ggml-org/llama.cpp/pull/29385)
