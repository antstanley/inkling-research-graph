---
type: document
title: "added implementation of DRY sampler by l3utterfly · Pull Request #6839 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/6839
description: Findings from the retrieved public document.
source_sha256: f6feec48dd59c28add57d46ba9449c70bad6139646efc13ddfff96232ac54ae1
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The llama.cpp contribution ports the DRY repetition sampler to C++. [Primary source](https://github.com/ggml-org/llama.cpp/pull/6839)
- DRY penalizes tokens that previously followed a matching sequence in the context. [Primary source](https://github.com/ggml-org/llama.cpp/pull/6839)

## Extracted text segment 2

- A contributor reported that the DRY sampler reduced repetition in their generated text. [Primary source](https://github.com/ggml-org/llama.cpp/pull/6839)
- The proposed server implementation accepts DRY sequence breakers as either a string array or a string containing a JSON-encoded array. [Primary source](https://github.com/ggml-org/llama.cpp/pull/6839)

## Extracted text segment 3

- The author reported that the original refactor failed to preserve sampler state. [Primary source](https://github.com/ggml-org/llama.cpp/pull/6839)
- The author opened pull request #9702 separately and credited another contributor as a co-author. [Primary source](https://github.com/ggml-org/llama.cpp/pull/6839)
