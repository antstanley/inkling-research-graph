---
type: document
title: "1.2. Programming Model — CUDA Programming Guide"
resource: https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html
description: Findings from the retrieved public document.
source_sha256: 7d0b3d03b9d51a88a958591e48ecc07fff213783830f8b0c22f7c44bb2b14589
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- CUDA applications begin execution on the CPU and run part of their code on the GPU. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html)
- In CUDA tile programming, the compiler distributes tile operations across the threads of a block. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html)

## Extracted text segment 2

- CUDA tiles are local to one block, and operations produce new tiles while leaving their inputs unchanged. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html)
- CUDA loads and stores transfer data between arrays and tiles using an index into a grid of equally sized, non-overlapping tiles. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html)
