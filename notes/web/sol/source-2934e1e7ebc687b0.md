---
type: document
title: "5.1. Compute Capabilities — CUDA Programming Guide"
resource: https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html
description: Findings from the retrieved public document.
source_sha256: 2c116eb13a1c4d851c0c6a40bde6c226bcc8b2f04dc78cf20ede3597110d0bc3
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- CUDA code compiled for an architecture-specific target runs only on GPUs with the compute capability specified by that target. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- Starting with compute capability 10.0, CUDA GPU families can span multiple compute capabilities and guarantee a common set of features across their members. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)

## Extracted text segment 2

- The CUDA C++ Standard Library supports querying GPU architecture traits at compile time or run time. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- CUDA device attributes query GPU-specific properties such as clock frequency and the number of streaming multiprocessors. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
