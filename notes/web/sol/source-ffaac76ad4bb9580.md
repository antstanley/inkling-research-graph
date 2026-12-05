---
type: document
title: "Optimizing Microsoft Bing Visual Search with NVIDIA Accelerated Libraries | NVIDIA Technical Blog"
resource: https://developer.nvidia.com/blog/optimizing-microsoft-bing-visual-search-with-nvidia-accelerated-libraries
description: Findings from the retrieved public document.
source_sha256: ffba86aa81bbe0f944c8fc38e84a7751651387bbe001c9bc07009a8c1cbb60b9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The source reports that Bing’s visual embedding pipeline rose from 88 to 452 queries per second after switching to TensorRT and GPU-accelerated image decoding and preprocessing. [Primary source](https://developer.nvidia.com/blog/optimizing-microsoft-bing-visual-search-with-nvidia-accelerated-libraries)
- Bing’s integration of nvImageCodec and CV-CUDA lets preprocessing use decoded images directly in GPU memory and avoids transfers through host memory. [Primary source](https://developer.nvidia.com/blog/optimizing-microsoft-bing-visual-search-with-nvidia-accelerated-libraries)

## Extracted text segment 2

- The source reports a 5.13x speedup for Microsoft Bing Visual Search after it adopted TensorRT, nvImageCodec for decoding, and CV-CUDA for preprocessing. [Primary source](https://developer.nvidia.com/blog/optimizing-microsoft-bing-visual-search-with-nvidia-accelerated-libraries)
- NVIDIA NIM packages pretrained models with their runtime components in containers for deployment across cloud, data center, and local systems. [Primary source](https://developer.nvidia.com/blog/optimizing-microsoft-bing-visual-search-with-nvidia-accelerated-libraries)
