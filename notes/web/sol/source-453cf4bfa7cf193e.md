---
type: document
title: "2.6. Unified and System Memory — CUDA Programming Guide"
resource: https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/understanding-memory.html
description: Findings from the retrieved public document.
source_sha256: d6229ab3c6907ad05f40a220c4e8f624db788ac73a18ddbd10cdc49852cac697
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- CUDA gives host memory and all GPU global memory in a process a shared virtual address space, with a distinct range for the CPU and each GPU. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/understanding-memory.html)
- On systems with HMM or ATS, CUDA treats all system memory as managed memory regardless of how it was allocated. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/understanding-memory.html)

## Extracted text segment 2

- CUDA requires page-locked host memory for asynchronous copies between the CPU and GPU. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/understanding-memory.html)
- The CUDA documentation reports that GPU kernels accessing mapped host memory over the CPU-GPU interconnect experience higher latency and lower bandwidth than when accessing device memory. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/understanding-memory.html)
