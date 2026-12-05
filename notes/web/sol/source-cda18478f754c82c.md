---
type: document
title: "llama.cpp/docs/backend/SYCL.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/SYCL.md
description: Findings from the retrieved public document.
source_sha256: 5889194c76ecec002ba39631b361609e4358bf447fc4f8787bb12521a34afe65
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The llama.cpp SYCL backend primarily targets Intel GPUs. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/SYCL.md)
- On an Intel Arc B570, the source reports that the oneAPI 2026.1 build processed 1,331 prompt tokens per second versus 434 for the 2025.3 release build using the same code. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/SYCL.md)

## Extracted text segment 2

- In llama.cpp's SYCL backend, tensor parallelism splits each model layer across the selected GPUs and requires flash attention. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/SYCL.md)
- The prebuilt Windows package bundles the SYCL runtime and its required DLLs. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/SYCL.md)

## Extracted text segment 3

- When device memory fills during quantized weight reordering, the SYCL backend can fall back to host memory and continue inference at reduced speed. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/SYCL.md)
- By default, tensor uploads use four 8 MiB pinned host slots so that copying into one slot can overlap with transferring the previous slot. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/SYCL.md)

## Extracted text segment 4

- The reordered Q8_0 matrix-vector kernel's wide-load variant reads four contiguous doublewords per operand. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/SYCL.md)
- The documentation identifies the frequency of recorded graph reuse as a factor in SYCL graph performance. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/SYCL.md)
