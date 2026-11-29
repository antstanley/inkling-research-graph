---
type: document
title: "llama.cpp/docs/build.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
description: Findings from the retrieved public document.
source_sha256: cce30baa94d7a25e9a01ef080c1c4c59f1d16aa1371ca63c74209bb308bd3933
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The llama library is the main deliverable of llama.cpp and exposes a C-style interface. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)
- The build guide reports that BLAS may speed up prompt processing at batch sizes above 32. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)
- On macOS, llama.cpp enables Metal by default and uses it to run computations on the GPU. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)

## Extracted text segment 2

- GGML_CUDA_P2P enables direct transfers between GPUs when the driver supports peer-to-peer access. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)
- The source reports that forcing custom CUDA matrix multiplication kernels for quantized models reduces VRAM use and slows large batches. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)
- On Linux, CUDA unified memory lets workloads fall back to system RAM when GPU VRAM fills up. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)

## Extracted text segment 3

- KleidiAI supplies optimized Arm CPU microkernels to the ggml CPU backend. llama.cpp selects a compatible kernel at runtime based on CPU features, tensor type, operation shape, and backend priority. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)
- KleidiAI build support is limited to AArch64/arm64 targets, including Linux, Apple, Windows, and Android’s arm64-v8a ABI. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)
- llama.cpp uses Emscripten to compile ggml’s WebGPU backend to WebAssembly for GPU access in supported browsers. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)
