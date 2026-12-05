---
type: document
title: "NVIDIA TensorRT-LLM Multiblock Attention Boosts Throughput by More Than 3x for Long Sequence Lengths on NVIDIA HGX H200 | NVIDIA Technical Blog"
resource: https://developer.nvidia.com/blog/nvidia-tensorrt-llm-multiblock-attention-boosts-throughput-by-more-than-3x-for-long-sequence-lengths-on-nvidia-hgx-h200
description: Findings from the retrieved public document.
source_sha256: 274ccc1cfd65d7ddef5d1de0e1c9f80a00dc3f67041d3e197f1af551ba937b51
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- TensorRT-LLM multiblock attention splits decode work into smaller blocks and distributes them across all streaming multiprocessors on a GPU. [Primary source](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-multiblock-attention-boosts-throughput-by-more-than-3x-for-long-sequence-lengths-on-nvidia-hgx-h200)
- NVIDIA reports that multiblock attention increased token throughput by up to 3.5 times on HGX H200 for very long sequences in low-latency scenarios, while maintaining the same time to first token. [Primary source](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-multiblock-attention-boosts-throughput-by-more-than-3x-for-long-sequence-lengths-on-nvidia-hgx-h200)
