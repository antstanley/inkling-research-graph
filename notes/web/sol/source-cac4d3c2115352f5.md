---
type: document
title: "kv-cache : add SWA support by ggerganov · Pull Request #13194 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/13194
description: Findings from the retrieved public document.
source_sha256: 764b5b561101eda18f7848d317099574adea43be982c3ad220ac9a2f67640815
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The interleaved sliding-window attention implementation uses separate KV caches for SWA and non-SWA layers. [Primary source](https://github.com/ggml-org/llama.cpp/pull/13194)
- The implementation can expand the SWA cache to the full context and disable token pruning to support advanced cache operations at the cost of higher memory use. [Primary source](https://github.com/ggml-org/llama.cpp/pull/13194)

## Extracted text segment 2

- In the reported four-GPU tests, Gemma 4 reused context across turns, while both Qwen3.6 variants reprocessed the full context each turn. [Primary source](https://github.com/ggml-org/llama.cpp/pull/13194)
- A local llama-server change writes sequence state to disk when switching away from a model and reloads it when switching back. [Primary source](https://github.com/ggml-org/llama.cpp/pull/13194)
