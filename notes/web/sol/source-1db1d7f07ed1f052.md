---
type: document
title: "llama : custom attention mask + parallel decoding + no context swaps by ggerganov · Pull Request #3228 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/3228
description: Findings from the retrieved public document.
source_sha256: ee195848b50676f3ad8e39febe5db7a7d5937445d3265b4fdf56e6eed1e77a96
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The llama.cpp change adds parallel decoding for sequences that share a prompt or use separate prompts. [Primary source](https://github.com/ggml-org/llama.cpp/pull/3228)
- The source reports that continuous batching decoded 128 sequences across 32 parallel streams in about 26 seconds on an RTX 4080. [Primary source](https://github.com/ggml-org/llama.cpp/pull/3228)

## Extracted text segment 2

- The unified KV cache stores data from multiple independent sequences in a shared buffer and uses a custom attention mask to select the relevant data. [Primary source](https://github.com/ggml-org/llama.cpp/pull/3228)
- The source describes the branch as ready for testing on CPU and Metal, with CUDA support still pending. [Primary source](https://github.com/ggml-org/llama.cpp/pull/3228)
