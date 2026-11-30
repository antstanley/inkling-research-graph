---
type: document
title: "4.15. L2 Cache Control — CUDA Programming Guide"
resource: https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/l2-cache-control.html
description: Findings from the retrieved public document.
source_sha256: b0a3cd02ddf524b7a9995e05daf6a87b5c9015a8ad6823f4275349feeff40171
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- CUDA access policy windows assign an L2 cache persistence policy to accesses within a contiguous region of global memory. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/l2-cache-control.html)
- Persisting accesses have priority in the reserved portion of L2 cache, while normal and streaming accesses can use it when persisting accesses leave it unused. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/l2-cache-control.html)
