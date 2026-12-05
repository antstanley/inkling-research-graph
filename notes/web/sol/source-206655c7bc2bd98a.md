---
type: document
title: "mtmd: cap max_image to ubatch for non_causal models by ngxson · Pull Request #29773 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/29773
description: Findings from the retrieved public document.
source_sha256: cf6434b366d46526fe575e45ca871ae83f7903eca59f6432c24a564fa077cc21
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The change caps image_max_tokens by default so it fits within n_ubatch. [Primary source](https://github.com/ggml-org/llama.cpp/pull/29773)
- The proposed C-compatible memory usage API returns an array of per-device entries with an explicit count to simplify bindings for other languages. [Primary source](https://github.com/ggml-org/llama.cpp/pull/29773)
