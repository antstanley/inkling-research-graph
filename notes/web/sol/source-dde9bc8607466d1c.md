---
type: document
title: "llama : add reranking support by ggerganov · Pull Request #9510 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/9510
description: Findings from the retrieved public document.
source_sha256: a72d4fdfe0f18c5fc52123c1ea71c34fae5a7c44b83de343c7ba77934c3152ce
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- libllama implements reranking through rank pooling, which adds a classification head at the end of the computation graph. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9510)
- The reported PDF benchmark scores each reranker by the zero-based position of the chunk containing the hidden answer, with zero indicating the top result. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9510)

## Extracted text segment 2

- The source reports that BAAI/bge-reranker-v2-m3 remained the highest-ranked model after the author added the subtle dataset. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9510)
- In the reported Chinese-language reranking test on Windows 11, the first and third prompts both scored -0.296. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9510)
