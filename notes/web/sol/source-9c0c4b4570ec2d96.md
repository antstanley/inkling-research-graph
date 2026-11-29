---
type: document
title: "quantize: add option to automatically choose optimal quant types to reach a file/bpw target size at lowest error by EAddario · Pull Request #15550 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/15550
description: Findings from the retrieved public document.
source_sha256: a03cd818498e97da685088bc9223da6d014468ee7bf210ac6b342bc7ea1857b3
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The quantization optimizer assigns bit widths to individual tensors to minimize estimated quantization error within a model-wide size budget. [Primary source](https://github.com/ggml-org/llama.cpp/pull/15550)
- The PR reports that optimized quantization matched or beat standard quantization on KLD in 93% of 238 tests across 34 models. [Primary source](https://github.com/ggml-org/llama.cpp/pull/15550)

## Extracted text segment 2

- The source reports that a new candidate selection algorithm produces quantized models whose bits per weight are closer to the target. [Primary source](https://github.com/ggml-org/llama.cpp/pull/15550)
- The source reports that the benchmark matched the stock and modified quantized model file sizes within 30 parts per million. [Primary source](https://github.com/ggml-org/llama.cpp/pull/15550)

## Extracted text segment 3

- A commenter reported that the patch restored the build on MSVC 14.52. [Primary source](https://github.com/ggml-org/llama.cpp/pull/15550)
- A commenter explained that the quantization optimizer converts a bits-per-weight target to bytes, which can introduce small rounding differences. [Primary source](https://github.com/ggml-org/llama.cpp/pull/15550)
