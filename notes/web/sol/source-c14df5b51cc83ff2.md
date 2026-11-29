---
type: document
title: "server : remove n_past by ggerganov · Pull Request #16818 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/16818
description: Findings from the retrieved public document.
source_sha256: da12839571f41b168e23645e6b4a885e1e5896d58036cac8c7780c3e19e63b89
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The PR removes n_past because slot.prompt.n_tokens() already provides the previous token count. [Primary source](https://github.com/ggml-org/llama.cpp/pull/16818)
- The described pos_next() calculation starts with the token count and replaces each multimodal chunk’s token count with its position count. [Primary source](https://github.com/ggml-org/llama.cpp/pull/16818)
