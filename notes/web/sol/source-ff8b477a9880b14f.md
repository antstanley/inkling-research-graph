---
type: document
title: "Matrix Multiplication Background"
resource: https://docs.nvidia.com/deeplearning/performance/pdf/Matrix-Multiplication-Background-User-Guide.pdf
description: Findings from the retrieved public document.
source_sha256: 718514c647352bc177008e20347aaa1bd538303e8cb06ccfdc02d5fb849ff7eb
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- GPUs split the GEMM output matrix into tiles and assign each tile to a thread block that accumulates results across the K dimension. [Primary source](https://docs.nvidia.com/deeplearning/performance/pdf/Matrix-Multiplication-Background-User-Guide.pdf)
- NVIDIA reports that FP16 GEMM ran fastest on the V100 when K was a multiple of eight in its comparison of cuBLAS 10.1 and 11.0. [Primary source](https://docs.nvidia.com/deeplearning/performance/pdf/Matrix-Multiplication-Background-User-Guide.pdf)

## Extracted text segment 2

- Tile quantization leaves some thread blocks with little useful work when the output matrix dimensions are not divisible by the tile dimensions. [Primary source](https://docs.nvidia.com/deeplearning/performance/pdf/Matrix-Multiplication-Background-User-Guide.pdf)
- NVIDIA reports that adding a partial wave on the A100 roughly halved throughput and doubled runtime as the matrix width increased from 1536 to 1544. [Primary source](https://docs.nvidia.com/deeplearning/performance/pdf/Matrix-Multiplication-Background-User-Guide.pdf)
