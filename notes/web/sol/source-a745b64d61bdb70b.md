---
type: document
title: "Merging tensors of larger models · Issue #1 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/issues/1
description: Findings from the retrieved public document.
source_sha256: a0d1eb69dc0a42a2daa16c6a5a638bd42ca4d193254ef93496a3b1f1cf1c8873
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A contributor reports that a change to the conversion script enabled them to merge the 30B and 65B model shards. [Primary source](https://github.com/ggml-org/llama.cpp/issues/1)
- At startup, the model loader iterates through the model shards and merges them dynamically in ggml buffers. [Primary source](https://github.com/ggml-org/llama.cpp/issues/1)
