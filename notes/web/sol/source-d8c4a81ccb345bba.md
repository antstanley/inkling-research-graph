---
type: document
title: "llama : add option to override model tensor buffers by slaren · Pull Request #11397 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/11397
description: Findings from the retrieved public document.
source_sha256: 6a6583d8e2e891d531108cfb892c4756960b5bdb85868301bd3e4e1b11b17f65
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The tensor override option uses C++ regular expressions to match tensor names and assign the matching tensors to a specified buffer type. [Primary source](https://github.com/ggml-org/llama.cpp/pull/11397)
- An informal DeepSeek R1 Q6 test reported that throughput rose from 4.65 to 6.95 tokens per second as GPU offloading increased from zero to 40 layers with expert tensors kept on the CPU. [Primary source](https://github.com/ggml-org/llama.cpp/pull/11397)

## Extracted text segment 2

- A tester reported that the tensor allocation failure occurred only when the prompt exceeded 450 tokens. [Primary source](https://github.com/ggml-org/llama.cpp/pull/11397)
- The discussion explains that ggml creates zero-size tensors to skip computing logits for prompt batches that do not require them. [Primary source](https://github.com/ggml-org/llama.cpp/pull/11397)

## Extracted text segment 3

- The llama-server logs show that block 0's attention query weights were assigned to the CPU. [Primary source](https://github.com/ggml-org/llama.cpp/pull/11397)
- The source reports that a test of mainline llama.cpp allowed tensor placement across two CUDA devices and the CPU in one configuration. [Primary source](https://github.com/ggml-org/llama.cpp/pull/11397)
