---
type: document
title: "llama : remove all_pos_0, all_pos_1, all_seq_id from llama_batch by ngxson · Pull Request #9745 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/9745
description: Findings from the retrieved public document.
source_sha256: 9c892c4e8da80e8ff8e7e6e6a9e915ed61ba7c2afd55f3b53e088418001a9464
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The author noticed the legacy llama_batch fields while working on support for mixing embeddings and tokens in one batch. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9745)
- The migration guide says llama_decode automatically tracks token positions when called with the updated llama_batch_get_one signature. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9745)
