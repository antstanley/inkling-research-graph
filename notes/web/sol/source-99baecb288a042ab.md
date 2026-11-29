---
type: document
title: "Penalty threshold: A mechanism for improving repetition penalties by p-e-w · Pull Request #5561 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/5561
description: Findings from the retrieved public document.
source_sha256: 9f7bb55747417909eabe9be4d7e08320c4eeb15c3f618eb56ac3a5cd4c043d43
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The proposed penalty_threshold parameter exempts tokens from repetition penalties when their relative frequency in the penalty context exceeds the threshold. [Primary source](https://github.com/ggml-org/llama.cpp/pull/5561)
- The proposal preserves existing repetition penalty behavior by setting the default threshold to 1.0, the maximum possible relative token frequency. [Primary source](https://github.com/ggml-org/llama.cpp/pull/5561)

## Extracted text segment 2

- The revised repetition filter sets its exclusion threshold by multiplying the penalty factor by the occurrence count of the most common token. [Primary source](https://github.com/ggml-org/llama.cpp/pull/5561)
- The source reports that the same prompt produced zero excluded token types at a penalty threshold of 1 and one at 0.9. [Primary source](https://github.com/ggml-org/llama.cpp/pull/5561)
