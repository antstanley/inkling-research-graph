---
type: document
title: "llama : load MTP tensors only if they are really used by fairydreaming · Pull Request #26296 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/26296
description: Findings from the retrieved public document.
source_sha256: 911a0d19f350fdf97a1df73409cc52ee15408c5574221be7114de03555f382cf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The pull request skips loading MTP tensors for supported GLM_DSA models when MTP speculative decoding is disabled. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26296)
- The source reports that Qwen3.6-27B-Q4_K_M generated 92.79 tokens per second with MTP enabled. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26296)
