---
type: document
title: "llama.cpp/docs/backend/SYCL.md at master · MrJackSpade/llama.cpp · GitHub"
resource: https://github.com/MrJackSpade/llama.cpp/blob/master/docs/backend/SYCL.md
description: Findings from the retrieved public document.
source_sha256: 32e02202b096b2275f9c97c68279b79bed11de6358661530381199387b5e9ce8
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The llama.cpp SYCL backend primarily targets Intel GPUs. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/docs/backend/SYCL.md)
- The release notes report that llama-2-7b with Q4_0 quantization rose from 42 to 55 tokens per second on the Arc A770 after a matrix multiplication optimization. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/docs/backend/SYCL.md)

## Extracted text segment 2

- The llama.cpp Windows guide identifies Level Zero as the default SYCL backend for device selection. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/docs/backend/SYCL.md)
- The guide says host memory fallback lets inference continue at reduced speed when GPU memory fills during quantized weight reordering. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/docs/backend/SYCL.md)

## Extracted text segment 3

- The troubleshooting guide recommends reducing the context size when the default context consumes too much device memory. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/docs/backend/SYCL.md)
- The guide asks users to tag issue and pull request titles with the SYCL prefix so contributors can identify and address them quickly. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/docs/backend/SYCL.md)
