---
type: document
title: "server : allow RANK pooling batch splitting for causal LLM rerankers (ie. Qwen3 and Qwen3-VL) by timothywang21 · Pull Request #28876 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/28876
description: Findings from the retrieved public document.
source_sha256: 24deb2928519f0a7656971be01e971bc00dd09a863fe838cf42938e184e09b19
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The PR allows rerank models with causal attention to split prefill across physical batches, allowing inputs larger than n_ubatch. [Primary source](https://github.com/ggml-org/llama.cpp/pull/28876)
- The PR supports an effort to add full multimodal support to the /embedding and /rerank endpoints. [Primary source](https://github.com/ggml-org/llama.cpp/pull/28876)
