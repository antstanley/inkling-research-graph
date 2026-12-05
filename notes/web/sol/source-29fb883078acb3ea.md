---
type: document
title: "llama.cpp-dev/README-todo-counts.md at master · ggml-org/llama.cpp-dev · GitHub"
resource: https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md
description: Findings from the retrieved public document.
source_sha256: d50b28b17809e85903319e524dd09d505bbe097313ff0f3b4e9f2d3afe052706
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- The report counted 893 markers across 308 files at commit 918fe46. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)
- The report lists 33 markers in server-context.cpp, the highest count for any file in the tools directory. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)

## Extracted text segment 2

- The Jinja value implementation uses case-sensitive sorting in all cases, according to a source comment. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)
- The LEV conversion code supports only the label readout for large option sets in mode B, according to a source comment. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)

## Extracted text segment 3

- A ggml CPU comment proposes deciding which operations to fuse during graph planning. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)
- A ggml CUDA comment reports an approximately 10% performance regression after removing a break to support duplicate IDs. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)

## Extracted text segment 4

- A ggml CUDA comment proposes moving all GPU and quantization combinations to the MMA data layout. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)
- An OpenVINO backend comment records a temporary workaround for slow GPU GatherMatmul prefill when the token count exceeds 16. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)

## Extracted text segment 5

- A WebGPU shader comment reports that f16 accumulation produces NaNs in the subgroup matrix path on Metal devices for models such as Qwen2.5. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)
- A WebGPU backend comment describes using maxBufferSize for both free and total memory reporting. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)

## Extracted text segment 6

- A source comment says the DSV4 key-value cache supports only non-unified mode even when the unified flag is set. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)
- A Chameleon model comment says suppressing image tokens enables text-only output. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)

## Extracted text segment 7

- A backend test comment attributes SYCL's nondeterministic handling of ties to its use of an atomic counter. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)
- The speaker encoder source reports that residual codes match the reference 89–98% of the time on Metal versus 99% on CPU. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)

## Extracted text segment 8

- A server code comment identifies support for unequal-length sequences within ubatches as a requirement for sequence-dimension batching. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)
- A server code comment reports that the memory breakdown underestimates multimodal model memory because it omits mmproj. [Primary source](https://github.com/ggml-org/llama.cpp-dev/blob/master/README-todo-counts.md)
