---
type: document
title: "quantize: Handle user-defined pruning of whole layers (blocks) by EAddario · Pull Request #13037 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/13037
description: Findings from the retrieved public document.
source_sha256: 7015bd16f31bfdbb5868c3ab9eadf82e02c4cad44dbd49d6d91be0cd8722d0cd
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The change lets users prune all tensors from selected repeating model layers and renumbers the remaining layers to keep the sequence contiguous. [Primary source](https://github.com/ggml-org/llama.cpp/pull/13037)
- The author reports testing layer pruning with single-file and split-file inputs and outputs, including cases that selected the first layer, the last layer, and nonexistent layers. [Primary source](https://github.com/ggml-org/llama.cpp/pull/13037)
